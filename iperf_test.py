import parser


class TestSuite:
    def test_iperf3_client_connection(self, client):
        stdout, error, error_serv = client
        print(f"\n> Received from fixture client:\n{stdout}")
        assert not error_serv, f"SSH server error: {error_serv}"
        assert not error, f"Client error: {error}"

        parsed_data = parser.parser(stdout)
        assert len(parsed_data) > 0, "No traffic intervals parsed from iperf3 output"
        for value in parsed_data:
            assert value['Transfer'] > 2 and value['Bitrate'] > 20
