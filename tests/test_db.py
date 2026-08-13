from cropcast import db


def test_session_creates_tables(tmp_path):
    engine = db.get_engine("sqlite:///{}/test.db".format(tmp_path))
    session = db.get_session(engine)
    session.add(
        db.YieldRecord(
            county="Fresno",
            year=2020,
            acres=100.0,
            rainfall_mm=300.0,
            mean_temp_c=18.0,
            yield_bu=150.0,
        )
    )
    session.commit()
    assert db.count_records(engine) == 1


def test_fetch_by_id(tmp_path):
    engine = db.get_engine("sqlite:///{}/test2.db".format(tmp_path))
    session = db.get_session(engine)
    record = db.YieldRecord(county="Kern", year=2020, yield_bu=100.0)
    session.add(record)
    session.commit()
    assert db.fetch_by_id(session, record.id).county == "Kern"
