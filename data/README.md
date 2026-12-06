# Dataset workspace

The `raw/` and `processed/` directories are local-only and are excluded from Git.

## Before downloading anything

For each candidate dataset, record the following in the project report:

| Field | Record |
|---|---|
| Dataset name/version | Exact release name |
| Official source | URL and access date |
| Licence | Exact licence text/link and relevant conditions |
| Intended use | Training, modification, publication, redistribution |
| Archive details | Downloaded filename, byte size, checksum if practical |
| Content | Actual image count, annotation count, image formats |
| Classes | Exact class IDs and names from the release |
| Splits | Official split details and any project-generated split |
| Processing | Filtering, conversion, deduplication, grouping |

Do not rely on blog posts or secondary summaries for final file counts or licence claims. Inspect the actual downloaded release and its accompanying terms.

## Road-damage candidate

RDD2022 is an initial candidate, not yet approved for this repository's experiments. Verify the official release, country subset, annotation availability, class mapping, split definition, and licence before use. Keep its original files unchanged in `raw/`.

## Traffic-sign candidate

An Indian traffic-sign dataset will be selected only after verifying access, annotation quality, class definitions, and licence conditions. Begin with a small, defensible class scope rather than assuming all published categories can be used.

## Local layout

```text
data/
├── raw/        # Original archives/extracted files; never commit
└── processed/  # Converted/split data; never commit
```

The initial inventory script counts file extensions only:

```bash
python -m roadwise.data.audit --root data/raw
```

It does not prove images are readable or annotations are correct. Those checks will be added and tested as a separate task.
