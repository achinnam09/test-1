import argparse
import sys

from . import ingest, model
from .config import MODEL_PATH


def cmd_ingest(args):
    frame = ingest.read_csv(args.source)
    written = ingest.load_to_db(frame)
    print("ingested {} rows".format(written))
    return 0


def cmd_train(args):
    frame = ingest.read_csv(args.source)
    estimator, metrics = model.train(frame)
    model.save(estimator, args.output)
    print("rmse={rmse:.3f} r2={r2:.3f}".format(**metrics))
    return 0


def cmd_serve(args):
    from .webapp import app

    app.run(host=args.host, port=args.port, debug=args.debug)
    return 0


def build_parser():
    parser = argparse.ArgumentParser(prog="cropcast")
    sub = parser.add_subparsers(dest="command")

    p_ingest = sub.add_parser("ingest")
    p_ingest.add_argument("--source", default="data/yields.csv")
    p_ingest.set_defaults(func=cmd_ingest)

    p_train = sub.add_parser("train")
    p_train.add_argument("--source", default="data/yields.csv")
    p_train.add_argument("--output", default=MODEL_PATH)
    p_train.set_defaults(func=cmd_train)

    p_serve = sub.add_parser("serve")
    p_serve.add_argument("--host", default="127.0.0.1")
    p_serve.add_argument("--port", type=int, default=5000)
    p_serve.add_argument("--debug", action="store_true")
    p_serve.set_defaults(func=cmd_serve)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv if argv is not None else sys.argv[1:])
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
