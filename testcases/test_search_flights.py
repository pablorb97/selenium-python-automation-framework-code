# Launch the travel website
# Provide going from location
# Provide going to location
# Select departure date
# Click on flight search button
# Select the filter 1 stop
# Verify that the filtered results show flights having only 1 stop
import pytest
import softest

from pages.yatra_launch_page import LaunchPage
from utilities.utils import Utils
from ddt import ddt, data, file_data, unpack


@pytest.mark.usefixtures("setup")
@ddt
class TestSearchAndVerifyFilter(softest.TestCase):
    log = Utils.custom_logger()

    @pytest.fixture(autouse=True)
    def class_setup(self):
        # Launch browser and opening the travel website
        lp = LaunchPage(self.driver)

        # Verify that the filtered results show flights having only 1 stop
        ut = Utils()

    # @data(("New Delhi", "New York", "24/08/2021", "1 Stop"),
    #       ("BOM", "New York", "28/10/2021", "2 Stop"))
    # @unpack
    @file_data("../testdata/testdata.json")
    def test_search_flights_1_stop(self, going_from, going_to, date, stops):

        # Search Flights
        search_flight_results = self.lp.searchFlights(going_from, going_to, date,)

        # To handle dynamic scroll
        self.lp.page_scroll()

        # Select the filter 1 stop
        search_flight_results.filter_flights_by_stop(stops)
        all_stops1 = search_flight_results.get_search_flight_results()
        self.log.info(len(all_stops1))

        # Verify that the filtered results show flights having only 1 stop
        self.ut.assertListItemText(all_stops1, stops)

    # def test_search_flights_2_stop(self):
    #
    #     # Search Flights
    #     search_flight_results = lp.searchFlights("New Delhi", "New York", "24/08/2021")
    #
    #     # To handle dynamic scroll
    #     self.lp.page_scroll()
    #
    #     # Select the filter 2 stop
    #     search_flight_results.filter_flights_by_stop("2 Stop")
    #     all_stops2 = search_flight_results.get_search_flight_results()
    #     print(len(all_stops2))
    #
    #     # Verify that the filtered results show flights having only 1 stop
    #     self.ut.assertListItemText(all_stops2, "2 Stop")