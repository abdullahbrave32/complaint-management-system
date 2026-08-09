import statistics
from collections import Counter
import pandas as pd


class AnalyticsService:

    def __init__(self, database_manager):
        self.database = database_manager

    # ==================================================
    # GET DATA
    # ==================================================

    def get_complaints(self):
        return self.database.get_all_complaints()

    def get_dataframe(self):

        complaints = self.get_complaints()

        if not complaints:
            return pd.DataFrame()

        return pd.DataFrame(complaints)

    # ==================================================
    # BASIC COUNT
    # ==================================================

    def total_complaints(self):

        return len(self.get_complaints())

    # ==================================================
    # CATEGORY FREQUENCY
    # ==================================================

    def category_frequency(self):

        complaints = self.get_complaints()

        categories = [
            c.get("category")
            for c in complaints
            if c.get("category")
        ]

        return Counter(categories)

    # ==================================================
    # PRIORITY FREQUENCY
    # ==================================================

    def priority_frequency(self):

        complaints = self.get_complaints()

        priorities = [
            c.get("priority")
            for c in complaints
            if c.get("priority")
        ]

        return Counter(priorities)

    # ==================================================
    # STATUS FREQUENCY
    # ==================================================

    def status_frequency(self):

        complaints = self.get_complaints()

        statuses = [
            c.get("status")
            for c in complaints
            if c.get("status")
        ]

        return Counter(statuses)

    # ==================================================
    # LOCATION FREQUENCY
    # ==================================================

    def location_frequency(self):

        complaints = self.get_complaints()

        locations = [
            c.get("location")
            for c in complaints
            if c.get("location")
        ]

        return Counter(locations)

    # ==================================================
    # PRIORITY NUMERICAL VALUES
    # ==================================================

    def priority_values(self):

        mapping = {
            "Low": 1,
            "Medium": 2,
            "High": 3,
            "Critical": 4
        }

        values = []

        for complaint in self.get_complaints():

            priority = complaint.get("priority")

            if priority in mapping:

                values.append(
                    mapping[priority]
                )

        return values

    # ==================================================
    # MEAN
    # ==================================================

    def mean_priority(self):

        values = self.priority_values()

        if not values:
            return 0

        return statistics.mean(values)

    # ==================================================
    # MEDIAN
    # ==================================================

    def median_priority(self):

        values = self.priority_values()

        if not values:
            return 0

        return statistics.median(values)

    # ==================================================
    # MODE
    # ==================================================

    def mode_priority(self):

        values = self.priority_values()

        if not values:
            return "N/A"

        try:

            return statistics.mode(values)

        except statistics.StatisticsError:

            return "No unique mode"

    # ==================================================
    # MINIMUM
    # ==================================================

    def minimum_priority(self):

        values = self.priority_values()

        if not values:
            return 0

        return min(values)

    # ==================================================
    # MAXIMUM
    # ==================================================

    def maximum_priority(self):

        values = self.priority_values()

        if not values:
            return 0

        return max(values)

    # ==================================================
    # RANGE
    # ==================================================

    def priority_range(self):

        values = self.priority_values()

        if not values:
            return 0

        return max(values) - min(values)

    # ==================================================
    # VARIANCE
    # ==================================================

    def priority_variance(self):

        values = self.priority_values()

        if len(values) < 2:
            return 0

        return statistics.variance(values)

    # ==================================================
    # STANDARD DEVIATION
    # ==================================================

    def priority_standard_deviation(self):

        values = self.priority_values()

        if len(values) < 2:
            return 0

        return statistics.stdev(values)

    # ==================================================
    # QUARTILES
    # ==================================================

    def quartiles(self):

        values = sorted(
            self.priority_values()
        )

        if len(values) < 2:

            return {
                "Q1": 0,
                "Q2": 0,
                "Q3": 0
            }

        q2 = statistics.median(values)

        n = len(values)

        if n % 2 == 0:

            lower = values[:n // 2]

            upper = values[n // 2:]

        else:

            lower = values[:n // 2]

            upper = values[
                n // 2 + 1:
            ]

        q1 = statistics.median(lower)

        q3 = statistics.median(upper)

        return {
            "Q1": q1,
            "Q2": q2,
            "Q3": q3
        }

    # ==================================================
    # IQR
    # ==================================================

    def iqr(self):

        quartiles = self.quartiles()

        return (
            quartiles["Q3"]
            - quartiles["Q1"]
        )

    # ==================================================
    # LOWER FENCE
    # ==================================================

    def lower_fence(self):

        quartiles = self.quartiles()

        return (
            quartiles["Q1"]
            - (1.5 * self.iqr())
        )

    # ==================================================
    # UPPER FENCE
    # ==================================================

    def upper_fence(self):

        quartiles = self.quartiles()

        return (
            quartiles["Q3"]
            + (1.5 * self.iqr())
        )

    # ==================================================
    # COMPLETE STATISTICS
    # ==================================================

    def get_statistics(self):

        quartiles = self.quartiles()

        return {

            "total_complaints":
                self.total_complaints(),

            "category_frequency":
                dict(
                    self.category_frequency()
                ),

            "priority_frequency":
                dict(
                    self.priority_frequency()
                ),

            "status_frequency":
                dict(
                    self.status_frequency()
                ),

            "location_frequency":
                dict(
                    self.location_frequency()
                ),

            "mean":
                self.mean_priority(),

            "median":
                self.median_priority(),

            "mode":
                self.mode_priority(),

            "minimum":
                self.minimum_priority(),

            "maximum":
                self.maximum_priority(),

            "range":
                self.priority_range(),

            "variance":
                self.priority_variance(),

            "standard_deviation":
                self.priority_standard_deviation(),

            "Q1":
                quartiles["Q1"],

            "Q2":
                quartiles["Q2"],

            "Q3":
                quartiles["Q3"],

            "IQR":
                self.iqr(),

            "lower_fence":
                self.lower_fence(),

            "upper_fence":
                self.upper_fence()
        }