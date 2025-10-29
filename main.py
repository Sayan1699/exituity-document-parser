
#!/usr/bin/env python3
import argparse, json, os, sys
from exituity_parser import parse_file, parse_directory

def main():
    ap = argparse.ArgumentParser(description="Exituity Document Parsing Module")
    ap.add_argument("path", help="File or directory to parse")
    ap.add_argument("-o","--out", help="Output JSON file (for single file) or directory (for folder). Default: stdout for single file.", default=None)
    args = ap.parse_args()

    if os.path.isdir(args.path):
        out_dir = args.out or os.path.join(args.path, "parsed_outputs")
        os.makedirs(out_dir, exist_ok=True)
        docs = parse_directory(args.path)
        for d in docs:
            name = os.path.splitext(d.metadata.file_name)[0] + ".json"
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
                json.dump(d.to_dict(), f, ensure_ascii=False, indent=2)
        print(f"Wrote {len(docs)} outputs to {out_dir}")
    else:
        d = parse_file(args.path)
        if not d:
            print("No parser could handle this file or an error occurred.", file=sys.stderr)
            sys.exit(1)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                json.dump(d.to_dict(), f, ensure_ascii=False, indent=2)
            print(f"Wrote {args.out}")
        else:
            print(json.dumps(d.to_dict(), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
