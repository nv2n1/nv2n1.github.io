---
title: "mlr(1)"
name: "mlr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlr/"
description: "Miller -- like awk, sed, cut, join, and sort for name-indexed data such as CSV and tabular JSON."
---

<p>Miller -- like awk, sed, cut, join, and sort for name-indexed data such as CSV and tabular JSON.</p> <h2>SYNOPSIS</h2>
<p>Usage: mlr [flags] {verb} [verb-dependent options ...] {zero or more file names}</p><p>If zero file names are provided, standard input is read, e.g. mlr --csv sort -f shape example.csv</p><p>Output of one verb may be chained as input to another using "then", e.g. mlr --csv stats1 -a min,mean,max -f quantity then sort -f color example.csv</p><p>Please see 'mlr help topics' for more information. Please also see https://miller.readthedocs.io</p><h2>DESCRIPTION</h2>
<p>Miller operates on key-value-pair data while the familiar Unix tools operate on integer-indexed fields: if the natural data structure for the latter is the array, then Miller's natural data structure is the insertion-ordered hash map. This encompasses a variety of data formats, including but not limited to the familiar CSV, TSV, and JSON. (Miller can handle positionally-indexed data as a special case.) This manpage documents mlr 6.18.1.</p> <h2>EXAMPLES</h2>
 <pre>mlr --icsv --opprint cat example.csv
mlr --icsv --opprint sort -f shape example.csv
mlr --icsv --opprint sort -f shape -nr index example.csv
mlr --icsv --opprint cut -f flag,shape example.csv
mlr --csv filter '$color == &quot;red&quot;' example.csv
mlr --icsv --ojson put '$ratio = $quantity / $rate' example.csv
mlr --icsv --opprint --from example.csv sort -nr index then cut -f shape,quantity</pre> <h2>FILE FORMATS</h2> <pre>CSV/CSV-lite: comma-separated values with separate header line
TSV: same but with tabs in places of commas
+---------------------+
| apple,bat,cog       |
| 1,2,3               | Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| 4,5,6               | Record 2: &quot;apple&quot;:&quot;4&quot;, &quot;bat&quot;:&quot;5&quot;, &quot;cog&quot;:&quot;6&quot;
+---------------------+
JSON (array of objects):
+---------------------+
| [                   |
| {                   |
|  &quot;apple&quot;: 1,        | Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
|  &quot;bat&quot;: 2,          |
|  &quot;cog&quot;: 3           |
| },                  |
| {                   |
|   &quot;dish&quot;: {         | Record 2: &quot;dish.egg&quot;:&quot;7&quot;,
|     &quot;egg&quot;: 7,       | &quot;dish.flint&quot;:&quot;8&quot;, &quot;garlic&quot;:&quot;&quot;
|     &quot;flint&quot;: 8      |
|   },                |
|   &quot;garlic&quot;: &quot;&quot;      |
| }                   |
| ]                   |
+---------------------+
JSON Lines (sequence of one-line objects):
+------------------------------------------------+
| {&quot;apple&quot;: 1, &quot;bat&quot;: 2, &quot;cog&quot;: 3}               |
| {&quot;dish&quot;: {&quot;egg&quot;: 7, &quot;flint&quot;: 8}, &quot;garlic&quot;: &quot;&quot;} |
+------------------------------------------------+
  Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
  Record 2: &quot;dish:egg&quot;:&quot;7&quot;, &quot;dish:flint&quot;:&quot;8&quot;, &quot;garlic&quot;:&quot;&quot;
YAML (single document = object or array of objects; multiple documents with ---):
+---------------------+
| apple: 1            |
| bat: 2              | Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| cog: 3              |
| ---                 |
| dish: 7             | Record 2: &quot;dish&quot;:&quot;7&quot;, &quot;egg&quot;:&quot;8&quot;
| egg: 8              |
+---------------------+
PPRINT: pretty-printed tabular
+---------------------+
| apple bat cog       |
| 1     2   3         | Record 1: &quot;apple:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| 4     5   6         | Record 2: &quot;apple&quot;:&quot;4&quot;, &quot;bat&quot;:&quot;5&quot;, &quot;cog&quot;:&quot;6&quot;
+---------------------+
Markdown tabular:
+-----------------------+
| | apple | bat | cog | |
| | ---   | --- | --- | |
| | 1     | 2   | 3   | | Record 1: &quot;apple:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| | 4     | 5   | 6   | | Record 2: &quot;apple&quot;:&quot;4&quot;, &quot;bat&quot;:&quot;5&quot;, &quot;cog&quot;:&quot;6&quot;
+-----------------------+
XTAB: pretty-printed transposed tabular
+---------------------+
| apple 1             | Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| bat   2             |
| cog   3             |
|                     |
| dish 7              | Record 2: &quot;dish&quot;:&quot;7&quot;, &quot;egg&quot;:&quot;8&quot;
| egg  8              |
+---------------------+
DKVP: delimited key-value pairs (Miller default format)
+---------------------+
| apple=1,bat=2,cog=3 | Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| dish=7,egg=8,flint  | Record 2: &quot;dish&quot;:&quot;7&quot;, &quot;egg&quot;:&quot;8&quot;, &quot;3&quot;:&quot;flint&quot;
+---------------------+
DKVPX: delimited key-value pairs with CSV-style quoting
+----------------------------------+
| apple=1,bat=2,cog=3              | Record 1: &quot;apple&quot;:&quot;1&quot;, &quot;bat&quot;:&quot;2&quot;, &quot;cog&quot;:&quot;3&quot;
| &quot;x,y&quot;=&quot;a,b,c&quot;,z=3                | Record 2: &quot;x,y&quot;:&quot;a,b,c&quot;, &quot;z&quot;:&quot;3&quot;
+----------------------------------+
NIDX: implicitly numerically indexed (Unix-toolkit style)
+---------------------+
| the quick brown     | Record 1: &quot;1&quot;:&quot;the&quot;, &quot;2&quot;:&quot;quick&quot;, &quot;3&quot;:&quot;brown&quot;
| fox jumped          | Record 2: &quot;1&quot;:&quot;fox&quot;, &quot;2&quot;:&quot;jumped&quot;
+---------------------+
DCF: Debian control file format
+------------+
| apple: 1   |
| bat: 2     |
| cog: 3     |
|            |
| dish: 7    |
| egg: 8     |
| 3: flint   |
+------------+</pre> <h2>HELP OPTIONS</h2> <pre>Type 'mlr help {topic}' for any of the following:
Essentials:
  mlr help topics
  mlr help basic-examples
  mlr help file-formats
Flags:
  mlr help flags
  mlr help flag
  mlr help list-separator-aliases
  mlr help list-separator-regex-aliases
  mlr help comments-in-data-flags
  mlr help compressed-data-flags
  mlr help csv/tsv-only-flags
  mlr help dkvp-only-flags
  mlr help file-format-flags
  mlr help flatten-unflatten-flags
  mlr help format-conversion-keystroke-saver-flags
  mlr help json-only-flags
  mlr help legacy-flags
  mlr help miscellaneous-flags
  mlr help output-colorization-flags
  mlr help pprint-only-flags
  mlr help profiling-flags
  mlr help separator-flags
Verbs:
  mlr help list-verbs
  mlr help usage-verbs
  mlr help verb
Functions:
  mlr help list-functions
  mlr help list-function-classes
  mlr help list-functions-in-class
  mlr help usage-functions
  mlr help usage-functions-by-class
  mlr help function
Keywords:
  mlr help list-keywords
  mlr help usage-keywords
  mlr help keyword
Other:
  mlr help auxents
  mlr help terminals
  mlr help mlrrc
  mlr help output-colorization
  mlr help type-arithmetic-info
  mlr help type-arithmetic-info-extended
Shorthands:
  mlr -g = mlr help flags
  mlr -l = mlr help list-verbs
  mlr -L = mlr help usage-verbs
  mlr -f = mlr help list-functions
  mlr -F = mlr help usage-functions
  mlr -k = mlr help list-keywords
  mlr -K = mlr help usage-keywords
Lastly, 'mlr help ...' will search for your exact text '...' using the sources of
’mlr help flag', 'mlr help verb', 'mlr help function', and 'mlr help keyword'.
Use 'mlr help find ...' for approximate (substring) matches, e.g. 'mlr help find map'
for all things with &quot;map&quot; in their names.</pre> <h2>VERB LIST</h2> <pre>altkv bar bootstrap case cat check clean-whitespace count-distinct count
count-similar cut decimate fill-down fill-empty filter flatten format-values
fraction gap grep group-by group-like gsub having-fields head histogram
json-parse json-stringify join label latin1-to-utf8 least-frequent
merge-fields most-frequent nest nothing put regularize remove-empty-columns
rename reorder repeat reshape sample sec2gmtdate sec2gmt seqgen shuffle
skip-trivial-records sort sort-within-records sparsify split ssub stats1
stats2 step sub summary surv tac tail tee template top utf8-to-latin1
unflatten uniq unspace unsparsify</pre> <h2>FUNCTION LIST</h2> <pre>abs acos acosh antimode any append apply arrayify asin asinh asserting_absent
asserting_array asserting_bool asserting_boolean asserting_empty
asserting_empty_map asserting_error asserting_float asserting_int
asserting_map asserting_nonempty_map asserting_not_array asserting_not_empty
asserting_not_map asserting_not_null asserting_null asserting_numeric
asserting_present asserting_string atan atan2 atanh bitcount boolean
capitalize cbrt ceil clean_whitespace collapse_whitespace concat contains cos
cosh count depth dhms2fsec dhms2sec distinct_count erf erfc every exec exp
expm1 flatten float floor fmtifnum fmtnum fold format fsec2dhms fsec2hms
get_keys get_values gmt2localtime gmt2nsec gmt2sec gssub gsub haskey hasvalue
hexfmt hms2fsec hms2sec hostname index int invqnorm is_absent is_array is_bool
is_boolean is_empty is_empty_map is_error is_float is_int is_map is_nan
is_nonempty_map is_not_array is_not_empty is_not_map is_not_null is_null
is_numeric is_present is_string joink joinkv joinv json_parse json_stringify
kurtosis latin1_to_utf8 leafcount leftpad length localtime2gmt localtime2nsec
localtime2sec log log10 log1p logifit lstrip madd mapdiff mapexcept mapselect
mapsum max maxlen md5 mean meaneb median mexp min minlen mmul mode msub next
nsec2gmt nsec2gmtdate nsec2localdate nsec2localtime null_count os percentile
percentiles pow qnorm reduce regextract regextract_or_else rightpad round
roundm rstrip sec2dhms sec2gmt sec2gmtdate sec2hms sec2localdate sec2localtime
select sgn sha1 sha256 sha512 sin sinh skewness sort sort_collection splita
splitax splitkv splitkvx splitnv splitnvx sqrt ssub stat stddev strfntime
strfntime_local strftime strftime_local string strip strlen strmatch strmatchx
strpntime strpntime_local strptime strptime_local sub substr substr0 substr1
sum sum2 sum3 sum4 sysntime system systime systimeint tan tanh tolower toupper
truncate typeof unflatten unformat unformatx upntime uptime urand urand32
urandelement urandint urandrange utf8_to_latin1 variance version ! != !=~ % &amp;
&amp;&amp; * ** + - . .* .+ .- ./ / // &lt; &lt;&lt; &lt;= &lt;=&gt; == =~ &gt; &gt;= &gt;&gt; &gt;&gt;&gt; ?: ?? ??? ^ ^^ |
|| ~</pre> <h2>COMMENTS-IN-DATA FLAGS</h2>
 <pre>Miller lets you put comments in your data, such as
    # This is a comment for a CSV file
    a,b,c
    1,2,3
    4,5,6
Notes:
* Comments are only honored at the start of a line.
* In the absence of any of the below four options, comments are data like
  any other text. (The comments-in-data feature is opt-in.)
* When `--pass-comments` is used, comment lines are written to standard output
  immediately upon being read; they are not part of the record stream.  Results
  may be counterintuitive. A suggestion is to place comments at the start of
  data files.
--pass-comments          Immediately print commented lines (prefixed by `#`)
                         within the input.
--pass-comments-with {string}
                         Immediately print commented lines within input, with
                         specified prefix. For CSV input format, the prefix
                         must be a single character.
--skip-comments          Ignore commented lines (prefixed by `#`) within the
                         input.
--skip-comments-with {string}
                         Ignore commented lines within input, with specified
                         prefix. For CSV input format, the prefix must be a
                         single character.</pre> <h2>COMPRESSED-DATA FLAGS</h2>
 <pre>Miller offers a few different ways to handle reading data files
	which have been compressed.
* Decompression done within the Miller process itself: `--bz2in` `--gzin` `--zin``--zstdin`
* Decompression done outside the Miller process: `--prepipe` `--prepipex`
Using `--prepipe` and `--prepipex` you can specify an action to be
taken on each input file.  The prepipe command must be able to read from
standard input; it will be invoked with `{command} &lt; {filename}`.  The
prepipex command must take a filename as argument; it will be invoked with
`{command} {filename}`.
Examples:
    mlr --prepipe gunzip
    mlr --prepipe zcat -cf
    mlr --prepipe xz -cd
    mlr --prepipe cat
Note that this feature is quite general and is not limited to decompression
utilities. You can use it to apply per-file filters of your choice.  For output
compression (or other) utilities, simply pipe the output:
`mlr ... | {your compression command} &gt; outputfilenamegoeshere`
Lastly, note that if `--prepipe` or `--prepipex` is specified, it replaces any
decisions that might have been made based on the file suffix. Likewise,
`--gzin`/`--bz2in`/`--zin``--zin` are ignored if `--prepipe` is also specified.
--bz2in                  Uncompress bzip2 within the Miller process. Done by
                         default if file ends in `.bz2`.
--gzin                   Uncompress gzip within the Miller process. Done by
                         default if file ends in `.gz`.
--prepipe {decompression command}
                         You can, of course, already do without this for
                         single input files, e.g. `gunzip &lt; myfile.csv.gz |
                         mlr ...`. Allowed at the command line, but not in
                         `.mlrrc` to avoid unexpected code execution.
--prepipe-bz2            Same as `--prepipe bz2`, except this is allowed in
                         `.mlrrc`.
--prepipe-gunzip         Same as `--prepipe gunzip`, except this is allowed in
                         `.mlrrc`.
--prepipe-zcat           Same as `--prepipe zcat`, except this is allowed in
                         `.mlrrc`.
--prepipe-zstdcat        Same as `--prepipe zstdcat`, except this is allowed
                         in `.mlrrc`.
--prepipex {decompression command}
                         Like `--prepipe` with one exception: doesn't insert
                         `&lt;` between command and filename at runtime. Useful
                         for some commands like `unzip -qc` which don't read
                         standard input. Allowed at the command line, but not
                         in `.mlrrc` to avoid unexpected code execution.
--zin                    Uncompress zlib within the Miller process. Done by
                         default if file ends in `.z`.
--zstdin                 Uncompress zstd within the Miller process. Done by
                         default if file ends in `.zstd`.</pre> <h2>CSV/TSV-ONLY FLAGS</h2>
 <pre>These are flags which are applicable to CSV format.
--allow-ragged-csv-input or --ragged or --allow-ragged-tsv-input
                         If a data line has fewer fields than the header line,
                         fill remaining keys with empty string. If a data line
                         has more fields than the header line, use integer
                         field labels as in the implicit-header case.
--csv-trim-leading-space Trims leading spaces in CSV data. Use this for data
                         like '&quot;foo&quot;, &quot;bar' which is non-RFC-4180 compliant,
                         but common.
--headerless-csv-output or --ho or --headerless-tsv-output
                         Print only CSV/TSV data lines; do not print CSV/TSV
                         header lines.
--implicit-csv-header or --headerless-csv-input or --hi or --implicit-tsv-header
                         Use 1,2,3,... as field labels, rather than from line
                         1 of input files. Tip: combine with `label` to
                         recreate missing headers.
--lazy-quotes            Accepts quotes appearing in unquoted fields, and
                         non-doubled quotes appearing in quoted fields.
--no-auto-unsparsify     For CSV/TSV output: if the record keys change from
                         one row to another, emit a blank line and a new
                         header line. This is non-compliant with RFC 4180 but
                         it helpful for heterogeneous data.
--no-implicit-csv-header or --no-implicit-tsv-header
                         Opposite of `--implicit-csv-header`. This is the
                         default anyway -- the main use is for the flags to
                         `mlr join` if you have main file(s) which are
                         headerless but you want to join in on a file which
                         does have a CSV/TSV header. Then you could use `mlr
                         --csv --implicit-csv-header join
                         --no-implicit-csv-header -l
                         your-join-in-with-header.csv ...
                         your-headerless.csv`.
--quote-all              Force double-quoting of CSV fields.
-N                       Keystroke-saver for `--implicit-csv-header
                         --headerless-csv-output`.</pre> <h2>DKVP-ONLY FLAGS</h2>
 <pre>These are flags which are applicable to DKVP format.
--incr-key               Without this option, keyless DKVP fields are keyed by
                         field number. For example: `a=10,b=20,30,d=40,50` is
                         ingested as `$a=10,$b=20,$3=30,$d=40,$5=50`. With
                         this option, they're keyed by a running counter of
                         keyless fields. For example: `a=10,b=20,30,d=40,50`
                         is ingested as `$a=10,$b=20,$1=30,$d=40,$2=50`.</pre> <h2>FILE-FORMAT FLAGS</h2>
 <pre>See the File formats doc page, and or `mlr help file-formats`, for more
about file formats Miller supports.
Examples: `--csv` for CSV-formatted input and output; `--icsv --opprint` for
CSV-formatted input and pretty-printed output.
Please use `--iformat1 --oformat2` rather than `--format1 --oformat2`.
The latter sets up input and output flags for `format1`, not all of which
are overridden in all cases by setting output format to `format2`.
--asv or --asvlite       Use ASV format for input and output data.
--csv or -c or --c2c     Use CSV format for input and output data.
--csvlite                Use CSV-lite format for input and output data.
--dcf                    Use Debian control file (DCF) format for input and
                         output data.
--dkvp or --d2d          Use DKVP format for input and output data.
--dkvpx                  Use DKVPX format for input and output data.
--gen-field-name         Specify field name for --igen. Defaults to &quot;i&quot;.
--gen-start              Specify start value for --igen. Defaults to 1.
--gen-step               Specify step value for --igen. Defaults to 1.
--gen-stop               Specify stop value for --igen. Defaults to 100.
--iasv or --iasvlite     Use ASV format for input data.
--icsv                   Use CSV format for input data.
--icsvlite               Use CSV-lite format for input data.
--idcf                   Use Debian control file (DCF) format for input data.
--idkvp                  Use DKVP format for input data.
--igen                   Ignore input files and instead generate sequential
                         numeric input using --gen-field-name, --gen-start,
                         --gen-step, and --gen-stop values. See also the
                         seqgen verb, which is more useful/intuitive.
--ijson                  Use JSON format for input data.
--ijsonl                 Use JSON Lines format for input data.
--imd or --imarkdown     Use markdown-tabular format for input data.
--inidx                  Use NIDX format for input data.
--io {format name}       Use format name for input and output data. For
                         example: `--io csv` is the same as `--csv`.
--ipprint                Use PPRINT format for input data.
--itsv                   Use TSV format for input data.
--itsvlite               Use TSV-lite format for input data.
--iusv or --iusvlite     Use USV format for input data.
--ixtab                  Use XTAB format for input data.
--iyaml                  Use YAML format for input data.
--json or -j or --j2j    Use JSON format for input and output data.
--jsonl or --l2l         Use JSON Lines format for input and output data.
--nidx or --n2n          Use NIDX format for input and output data.
--oasv or --oasvlite     Use ASV format for output data.
--ocsv                   Use CSV format for output data.
--ocsvlite               Use CSV-lite format for output data.
--odcf                   Use Debian control file (DCF) format for output data.
--odkvp                  Use DKVP format for output data.
--ojson                  Use JSON format for output data.
--ojsonl                 Use JSON Lines format for output data.
--omd or --omarkdown     Use markdown-tabular format for output data.
--onidx                  Use NIDX format for output data.
--opprint                Use PPRINT format for output data.
--otsv                   Use TSV format for output data.
--otsvlite               Use TSV-lite format for output data.
--ousv or --ousvlite     Use USV format for output data.
--oxtab                  Use XTAB format for output data.
--oyaml                  Use YAML format for output data.
--pprint or --p2p        Use PPRINT format for input and output data.
--tsv or -t or --t2t     Use TSV format for input and output data.
--tsvlite                Use TSV-lite format for input and output data.
--usv or --usvlite       Use USV format for input and output data.
--xtab or --x2x          Use XTAB format for input and output data.
--xvright                Right-justify values for XTAB format.
--yaml or --y2y          Use YAML format for input and output data.
-i {format name}         Use format name for input data. For example: `-i csv`
                         is the same as `--icsv`.
-o {format name}         Use format name for output data. For example: `-o
                         csv` is the same as `--ocsv`.</pre> <h2>FLATTEN-UNFLATTEN FLAGS</h2>
 <pre>These flags control how Miller converts record values which are maps or arrays, when input is JSON and output is non-JSON (flattening) or input is non-JSON and output is JSON (unflattening).
See the flatten/unflatten doc page https://miller.readthedocs.io/en/latest/flatten-unflatten for more information.
--flatsep or --jflatsep {string}
                         Separator for flattening multi-level JSON keys, e.g.
                         `{&quot;a&quot;:{&quot;b&quot;:3}}` becomes `a:b =&gt; 3` for non-JSON
                         formats. Defaults to `.`.
--no-auto-flatten        When output is non-JSON, suppress the default
                         auto-flatten behavior. Default: if `$y = [7,8,9]`
                         then this flattens to `y.1=7,y.2=8,y.3=9`, and
                         similarly for maps. With `--no-auto-flatten`, instead
                         we get `$y=[1, 2, 3]`.
--no-auto-unflatten      When input is non-JSON and output is JSON, suppress
                         the default auto-unflatten behavior. Default: if the
                         input has `y.1=7,y.2=8,y.3=9` then this unflattens to
                         `$y=[7,8,9]`. With `--no-auto-flatten`, instead we
                         get `${y.1}=7,${y.2}=8,${y.3}=9`.</pre> <h2>FORMAT-CONVERSION KEYSTROKE-SAVER FLAGS</h2>
 <pre>As keystroke-savers for format-conversion you may use the following.
The letters c, t, j, l, d, n, x, p, m, and y refer to formats CSV, TSV, JSON, JSON Lines,
DKVP, NIDX, XTAB, PPRINT, markdown, and YAML, respectively. DCF is also supported (use --dcf for DCF in and out).
| In\out   | CSV      | TSV      | JSON     | JSONL | DKVP  | NIDX  | XTAB  | PPRINT | Markdown | YAML   |
+----------+----------+----------+----------+-------+-------+-------+-------+--------+----------+--------+
| CSV      | --c2c,-c | --c2t    | --c2j    | --c2l | --c2d | --c2n | --c2x | --c2p  | --c2m    | --c2y  |
| TSV      | --t2c    | --t2t,-t | --t2j    | --t2l | --t2d | --t2n | --t2x | --t2p  | --t2m    | --t2y  |
| JSON     | --j2c    | --j2t    | --j2j,-j | --j2l | --j2d | --j2n | --j2x | --j2p  | --j2m    | --j2y  |
| JSONL    | --l2c    | --l2t    | --l2j    | --l2l | --l2d | --l2n | --l2x | --l2p  | --l2m    | --l2y  |
| DKVP     | --d2c    | --d2t    | --d2j    | --d2l | --d2d | --d2n | --d2x | --d2p  | --d2m    | --d2y  |
| NIDX     | --n2c    | --n2t    | --n2j    | --n2l | --n2d | --n2n | --n2x | --n2p  | --n2m    | --n2y  |
| XTAB     | --x2c    | --x2t    | --x2j    | --x2l | --x2d | --x2n | --x2x | --x2p  | --x2m    | --x2y  |
| PPRINT   | --p2c    | --p2t    | --p2j    | --p2l | --p2d | --p2n | --p2x | -p2p   | --p2m    | --p2y  |
| Markdown | --m2c    | --m2t    | --m2j    | --m2l | --m2d | --m2n | --m2x | --m2p  |          | --m2y  |
| YAML     | --y2c    | --y2t    | --y2j    | --y2l | --y2d | --y2n | --y2x | --y2p  | --y2m    | --y2y  |
-p                       Keystroke-saver for `--nidx --fs space --repifs`.
-T                       Keystroke-saver for `--nidx --fs tab`.</pre> <h2>JSON-ONLY FLAGS</h2>
 <pre>These are flags which are applicable to JSON output format.
--jlistwrap or --jl      Wrap JSON output in outermost `[ ]`. This is the
                         default for JSON output format.
--jvquoteall             Force all JSON values -- recursively into lists and
                         object -- to string.
--jvstack                Put one key-value pair per line for JSON output
                         (multi-line output). This is the default for JSON
                         output format.
--no-jlistwrap           Do not wrap JSON output in outermost `[ ]`. This is
                         the default for JSON Lines output format.
--no-jvstack             Put objects/arrays all on one line for JSON output.
                         This is the default for JSON Lines output format.
--no-yarray              Do not wrap YAML output in a single array document;
                         emit one YAML document per record with `---` between.
--yarray or --ya         Wrap YAML output in a single top-level array
                         document. This is the default for YAML output format.</pre> <h2>LEGACY FLAGS</h2>
 <pre>These are flags which don't do anything in the current Miller version.
They are accepted as no-op flags in order to keep old scripts from breaking.
--jknquoteint            Type information from JSON input files is now
                         preserved throughout the processing stream.
--jquoteall              Type information from JSON input files is now
                         preserved throughout the processing stream.
--json-fatal-arrays-on-input
                         Miller now supports arrays as of version 6.
--json-map-arrays-on-input
                         Miller now supports arrays as of version 6.
--json-skip-arrays-on-input
                         Miller now supports arrays as of version 6.
--jsonx                  The `--jvstack` flag is now default true in Miller 6.
--mmap                   Miller no longer uses memory-mapping to access data
                         files.
--no-mmap                Miller no longer uses memory-mapping to access data
                         files.
--ojsonx                 The `--jvstack` flag is now default true in Miller 6.
--quote-minimal          Ignored as of version 6. Types are inferred/retained
                         through the processing flow now.
--quote-none             Ignored as of version 6. Types are inferred/retained
                         through the processing flow now.
--quote-numeric          Ignored as of version 6. Types are inferred/retained
                         through the processing flow now.
--quote-original         Ignored as of version 6. Types are inferred/retained
                         through the processing flow now.
--vflatsep               Ignored as of version 6. This functionality is
                         subsumed into JSON formatting.</pre> <h2>MISCELLANEOUS FLAGS</h2>
 <pre>These are flags which don't fit into any other category.
--fflush                 Force buffered output to be written after every
                         output record. The default is flush output after
                         every record if the output is to the terminal, or
                         less often if the output is to a file or a pipe. The
                         default is a significant performance optimization for
                         large files. Use this flag to force frequent updates
                         even when output is to a pipe or file, at a
                         performance cost.
--files {filename}       Use this to specify a file which itself contains, one
                         per line, names of input files. May be used more than
                         once.
--from {filename}        Use this to specify an input file before the verb(s),
                         rather than after. May be used more than once.
                         Example: `mlr --from a.dat --from b.dat cat` is the
                         same as `mlr cat a.dat b.dat`.
--hash-records           This is an internal parameter which normally does not
                         need to be modified. It controls the mechanism by
                         which Miller accesses fields within records. In
                         general --no-hash-records is faster, and is the
                         default. For specific use-cases involving data having
                         many fields, and many of them being processed during
                         a given processing run, --hash-records might offer a
                         slight performance benefit.
--infer-int-as-float or -A
                         Cast all integers in data files to floats.
--infer-none or -S       Don't treat values like 123 or 456.7 in data files as
                         int/float; leave them as strings.
--infer-octal or -O      Treat numbers like 0123 in data files as numeric;
                         default is string. Note that 00--07 etc scan as int;
                         08-09 scan as float.
--load {filename}        Load DSL script file for all put/filter operations on
                         the command line. If the name following `--load` is a
                         directory, load all `*.mlr` files in that directory.
                         This is just like `put -f` and `filter -f` except
                         it's up-front on the command line, so you can do
                         something like `alias mlr='mlr --load ~/myscripts'`
                         if you like.
--mfrom {filenames}      Use this to specify one of more input files before
                         the verb(s), rather than after. May be used more than
                         once. The list of filename must end with `--`. This
                         is useful for example since `--from *.csv` doesn't do
                         what you might hope but `--mfrom *.csv --` does.
--mload {filenames}      Like `--load` but works with more than one filename,
                         e.g. `--mload *.mlr --`.
--no-dedupe-field-names  By default, if an input record has a field named `x`
                         and another also named `x`, the second will be
                         renamed `x_2`, and so on. With this flag provided,
                         the second `x`'s value will replace the first `x`'s
                         value when the record is read. This flag has no
                         effect on JSON input records, where duplicate keys
                         always result in the last one's value being retained.
--no-fflush              Let buffered output not be written after every output
                         record. The default is flush output after every
                         record if the output is to the terminal, or less
                         often if the output is to a file or a pipe. The
                         default is a significant performance optimization for
                         large files. Use this flag to allow less-frequent
                         updates when output is to the terminal. This is
                         unlikely to be a noticeable performance improvement,
                         since direct-to-screen output for large files has its
                         own overhead.
--no-hash-records        See --hash-records.
--norc                   Do not load a .mlrrc file.
--nr-progress-mod {m}    With m a positive integer: print filename and record
                         count to os.Stderr every m input records.
--ofmt {format}          E.g. `%.18f`, `%.0f`, `%9.6e`. Please use
                         sprintf-style codes (https://pkg.go.dev/fmt) for
                         floating-point numbers. If not specified, default
                         formatting is used. See also the `fmtnum` function
                         and the `format-values` verb.
--ofmte {n}              Use --ofmte 6 as shorthand for --ofmt %.6e, etc.
--ofmtf {n}              Use --ofmtf 6 as shorthand for --ofmt %.6f, etc.
--ofmtg {n}              Use --ofmtg 6 as shorthand for --ofmt %.6g, etc.
--records-per-batch {n}  This is an internal parameter for maximum number of
                         records in a batch size. Normally this does not need
                         to be modified, except when input is from `tail -f`.
                         See also
                         https://miller.readthedocs.io/en/latest/reference-main-flag-list/.
--s-no-comment-strip {file name}
                         Take command-line flags from file name, like -s, but
                         with no comment-stripping. For more information
                         please see
                         https://miller.readthedocs.io/en/latest/scripting/.
--seed {n}               with `n` of the form `12345678` or `0xcafefeed`. For
                         `put`/`filter` `urand`, `urandint`, and `urand32`.
--tz {timezone}          Specify timezone, overriding `$TZ` environment
                         variable (if any).
-I                       Process files in-place. For each file name on the
                         command line, output is written to a temp file in the
                         same directory, which is then renamed over the
                         original. Each file is processed in isolation: if the
                         output format is CSV, CSV headers will be present in
                         each output file, statistics are only over each
                         file's own records; and so on.
-n                       Process no input files, nor standard input either.
                         Useful for `mlr put` with `begin`/`end` statements
                         only. (Same as `--from /dev/null`.) Also useful in
                         `mlr -n put -v '...'` for analyzing abstract syntax
                         trees (if that's your thing).
-s {file name}           Take command-line flags from file name. For more
                         information please see
                         https://miller.readthedocs.io/en/latest/scripting/.
-x                       If any record has an error value in it, report it and
                         stop the process. The default is to print the field
                         value as `(error)` and continue.</pre> <h2>OUTPUT-COLORIZATION FLAGS</h2>
 <pre>Miller uses colors to highlight outputs. You can specify color preferences.
Note: output colorization does not work on Windows.
Things having colors:
* Keys in CSV header lines, JSON keys, etc
* Values in CSV data lines, JSON scalar values, etc in regression-test output
* Some online-help strings
Rules for coloring:
* By default, colorize output only if writing to stdout and stdout is a TTY.
    * Example: color: `mlr --csv cat foo.csv`
    * Example: no color: `mlr --csv cat foo.csv &gt; bar.csv`
    * Example: no color: `mlr --csv cat foo.csv | less`
* The default colors were chosen since they look OK with white or black
  terminal background, and are differentiable with common varieties of human
  color vision.
Mechanisms for coloring:
* Miller uses ANSI escape sequences only. This does not work on Windows
  except within Cygwin.
* Requires `TERM` environment variable to be set to non-empty string.
* Doesn't try to check to see whether the terminal is capable of 256-color
  ANSI vs 16-color ANSI. Note that if colors are in the range 0..15
  then 16-color ANSI escapes are used, so this is in the user's control.
How you can control colorization:
* Suppression/unsuppression:
    * Environment variable `export MLR_NO_COLOR=true` or `export NO_COLOR=true`
	  means don't color even if stdout+TTY.
    * Environment variable `export MLR_ALWAYS_COLOR=true` means do color
      even if not stdout+TTY.
      For example, you might want to use this when piping mlr output to `less -r`.
    * Command-line flags `--no-color` or `-M`, `--always-color` or `-C`.
* Color choices can be specified by using environment variables, or command-line
  flags, with values 0..255:
    * `export MLR_KEY_COLOR=208`, `MLR_VALUE_COLOR=33`, etc.:
        `MLR_KEY_COLOR` `MLR_VALUE_COLOR` `MLR_PASS_COLOR` `MLR_FAIL_COLOR`
        `MLR_REPL_PS1_COLOR` `MLR_REPL_PS2_COLOR` `MLR_HELP_COLOR`
    * Command-line flags `--key-color 208`, `--value-color 33`, etc.:
        `--key-color` `--value-color` `--pass-color` `--fail-color`
        `--repl-ps1-color` `--repl-ps2-color` `--help-color`
    * This is particularly useful if your terminal's background color clashes
      with current settings.
If environment-variable settings and command-line flags are both provided, the
latter take precedence.
Colors can be specified using names such as &quot;red&quot; or &quot;orchid&quot;: please see
`mlr --list-color-names` to see available names. They can also be specified using
numbers in the range 0..255, like 170: please see `mlr --list-color-codes`.
You can also use &quot;bold&quot;, &quot;underline&quot;, and/or &quot;reverse&quot;. Additionally, combinations of
those can be joined with a &quot;-&quot;, like &quot;red-bold&quot;, &quot;bold-170&quot;, &quot;bold-underline&quot;, etc.
--always-color or -C     Instructs Miller to colorize output even when it
                         normally would not. Useful for piping output to `less
                         -r`.
--fail-color             Specify the color (see `--list-color-codes` and
                         `--list-color-names`) for failing cases in `mlr
                         regtest`.
--help-color             Specify the color (see `--list-color-codes` and
                         `--list-color-names`) for highlights in `mlr help`
                         output.
--key-color              Specify the color (see `--list-color-codes` and
                         `--list-color-names`) for record keys.
--list-color-codes       Show the available color codes in the range 0..255,
                         such as 170 for example.
--list-color-names       Show the names for the available color codes, such as
                         `orchid` for example.
--no-color or -M         Instructs Miller to not colorize any output.
--pass-color             Specify the color (see `--list-color-codes` and
                         `--list-color-names`) for passing cases in `mlr
                         regtest`.
--value-color            Specify the color (see `--list-color-codes` and
                         `--list-color-names`) for record values.</pre> <h2>PPRINT-ONLY FLAGS</h2>
 <pre>These are flags which are applicable to PPRINT format.
--barred or --barred-output
                         Prints a border around PPRINT output.
--barred-input           When used in conjunction with --pprint, accepts
                         barred input.
--barred-unicode         Uses unicode printing chars for barred output
--fixed {string}         Fixed width specification. One of
                         'widths:&lt;col1-width&gt;,&lt;col2-width&gt;,...', left-align,
                         left-align-multi-word, right-align,
                         right-align-multi-word
--fw {string}            Shortcut for --fixed left-align-multi-word
--right                  Right-justifies all fields for PPRINT output.</pre> <h2>PROFILING FLAGS</h2>
 <pre>These are flags for profiling Miller performance.
--cpuprofile {CPU-profile file name}
                         Create a CPU-profile file for performance analysis.
                         Instructions will be printed to stderr. This flag
                         must be the very first thing after 'mlr' on the
                         command line.
--time                   Print elapsed execution time in seconds to stderr at
                         the end of the execution of the program.
--traceprofile           Create a trace-profile file for performance analysis.
                         Instructions will be printed to stderr. This flag
                         must be the very first thing after 'mlr' on the
                         command line.</pre> <h2>SEPARATOR FLAGS</h2>
 <pre>See the Separators doc page for more about record separators, field
separators, and pair separators. Also see the File formats doc page, or
`mlr help file-formats`, for more about the file formats Miller supports.
In brief:
* For DKVP records like `x=1,y=2,z=3`, the fields are separated by a comma,
  the key-value pairs are separated by a comma, and each record is separated
  from the next by a newline.
* Each file format has its own default separators.
* Most formats, such as CSV, don't support pair-separators: keys are on the CSV
  header line and values are on each CSV data line; keys and values are not
  placed next to one another.
* Some separators are not programmable: for example JSON uses a colon as a
  pair separator but this is non-modifiable in the JSON spec.
* You can set separators differently between Miller's input and output --
  hence `--ifs` and `--ofs`, etc.
Notes about line endings:
* Default line endings (`--irs` and `--ors`) are newline
  which is interpreted to accept carriage-return/newline files (e.g. on Windows)
  for input, and to produce platform-appropriate line endings on output.
Notes about all other separators:
* IPS/OPS are only used for DKVP and XTAB formats, since only in these formats
  do key-value pairs appear juxtaposed.
* IRS/ORS are ignored for XTAB format. Nominally IFS and OFS are newlines;
  XTAB records are separated by two or more consecutive IFS/OFS -- i.e.
  a blank line. Everything above about `--irs/--ors/--rs auto` becomes `--ifs/--ofs/--fs`
  auto for XTAB format. (XTAB's default IFS/OFS are &quot;auto&quot;.)
* OFS must be single-character for PPRINT format. This is because it is used
  with repetition for alignment; multi-character separators would make
  alignment impossible.
* OPS may be multi-character for XTAB format, in which case alignment is
  disabled.
* FS/PS are ignored for markdown format; RS is used.
* All FS and PS options are ignored for JSON format, since they are not relevant
  to the JSON format.
* You can specify separators in any of the following ways, shown by example:
  - Type them out, quoting as necessary for shell escapes, e.g.
    `--fs '|' --ips :`
  - C-style escape sequences, e.g. `--rs '\r\n' --fs '\t'`.
  - To avoid backslashing, you can use any of the following names:
          ascii_esc  = &quot;\x1b&quot;
          ascii_etx  = &quot;\x03&quot;
          ascii_fs   = &quot;\x1c&quot;
          ascii_gs   = &quot;\x1d&quot;
          ascii_null = &quot;\x00&quot;
          ascii_rs   = &quot;\x1e&quot;
          ascii_soh  = &quot;\x01&quot;
          ascii_stx  = &quot;\x02&quot;
          ascii_us   = &quot;\x1f&quot;
          asv_fs     = &quot;\x1f&quot;
          asv_rs     = &quot;\x1e&quot;
          colon      = &quot;:&quot;
          comma      = &quot;,&quot;
          cr         = &quot;\r&quot;
          crcr       = &quot;\r\r&quot;
          crlf       = &quot;\r\n&quot;
          crlfcrlf   = &quot;\r\n\r\n&quot;
          equals     = &quot;=&quot;
          lf         = &quot;\n&quot;
          lflf       = &quot;\n\n&quot;
          newline    = &quot;\n&quot;
          pipe       = &quot;|&quot;
          semicolon  = &quot;;&quot;
          slash      = &quot;/&quot;
          space      = &quot; &quot;
          tab        = &quot;\t&quot;
          usv_fs     = &quot;\xe2\x90\x9f&quot;
          usv_rs     = &quot;\xe2\x90\x9e&quot;
  - Similarly, you can use the following for `--ifs-regex` and `--ips-regex`:
          spaces     = &quot;( )+&quot;
          tabs       = &quot;(\t)+&quot;
          whitespace = &quot;([ \t])+&quot;
* Default separators by format:
        Format   FS     PS     RS
        csv      &quot;,&quot;    N/A    &quot;\n&quot;
        csvlite  &quot;,&quot;    N/A    &quot;\n&quot;
        dcf      N/A    N/A    N/A
        dkvp     &quot;,&quot;    &quot;=&quot;    &quot;\n&quot;
        dkvpx    &quot;,&quot;    &quot;=&quot;    &quot;\n&quot;
        gen      &quot;,&quot;    N/A    &quot;\n&quot;
        json     N/A    N/A    N/A
        markdown &quot; &quot;    N/A    &quot;\n&quot;
        nidx     &quot; &quot;    N/A    &quot;\n&quot;
        pprint   &quot; &quot;    N/A    &quot;\n&quot;
        tsv      &quot;	&quot;    N/A    &quot;\n&quot;
        xtab     &quot;\n&quot;   &quot; &quot;    &quot;\n\n&quot;
        yaml     N/A    N/A    N/A
--fs {string}            Specify FS for input and output.
--ifs {string}           Specify FS for input.
--ifs-regex {string}     Specify FS for input as a regular expression.
--ips {string}           Specify PS for input.
--ips-regex {string}     Specify PS for input as a regular expression.
--irs {string}           Specify RS for input.
--ofs {string}           Specify FS for output.
--ops {string}           Specify PS for output.
--ors {string}           Specify RS for output.
--ps {string}            Specify PS for input and output.
--repifs                 Let IFS be repeated: e.g. for splitting on multiple
                         spaces.
--rs {string}            Specify RS for input and output.</pre> <h2>AUXILIARY COMMANDS</h2> <pre>Available entries:
  mlr aux-list
  mlr hex
  mlr lecat
  mlr termcvt
  mlr unhex
For more information, please invoke mlr {subcommand} --help.</pre> <h2>MLRRC</h2> <pre>You can set up personal defaults via a $HOME/.mlrrc and/or ./.mlrrc.
For example, if you usually process CSV, then you can put &quot;--csv&quot; in your .mlrrc file
and that will be the default input/output format unless otherwise specified on the command line.
The .mlrrc file format is one &quot;--flag&quot; or &quot;--option value&quot; per line, with the leading &quot;--&quot; optional.
Hash-style comments and blank lines are ignored.
Sample .mlrrc:
# Input and output formats are CSV by default (unless otherwise specified
# on the mlr command line):
csv
# These are no-ops for CSV, but when I do use JSON output, I want these
# pretty-printing options to be used:
jvstack
jlistwrap
How to specify location of .mlrrc:
* If $MLRRC is set:
  o If its value is &quot;__none__&quot; then no .mlrrc files are processed.
  o Otherwise, its value (as a filename) is loaded and processed. If there are syntax
    errors, they abort mlr with a usage message (as if you had mistyped something on the
    command line). If the file can't be loaded at all, though, it is silently skipped.
  o Any .mlrrc in your home directory or current directory is ignored whenever $MLRRC is
    set in the environment.
* Otherwise:
  o If $HOME/.mlrrc exists, it's then processed as above.
  o If ./.mlrrc exists, it's then also processed as above.
  (I.e. current-directory .mlrrc defaults are stacked over home-directory .mlrrc defaults.)
* The command-line flag &quot;--norc&quot; can be used to suppress loading the .mlrrc file even when other
  conditions are met.
See also:
https://miller.readthedocs.io/en/latest/customization.html</pre> <h2>REPL</h2> <pre>Usage: mlr repl [options] {zero or more data-file names}
-v Prints the expressions's AST (abstract syntax tree), which gives
   full transparency on the precedence and associativity rules of
   Miller's grammar, to stdout.
-d Like -v but uses a parenthesized-expression format for the AST.
-D Like -d but with output all on one line.
-w Show warnings about uninitialized variables
-q Don't show startup banner
-s Don't show prompts
--load {DSL script file} Load script file before presenting the prompt.
   If the name following --load is a directory, load all &quot;*.mlr&quot; files
   in that directory.
--mload {DSL script files} -- Like --load but works with more than one filename,
   e.g. '--mload *.mlr --'.
-h|--help Show this message.
Or any --icsv, --ojson, etc. reader/writer options as for the main Miller command line.
Any data-file names are opened just as if you had waited and typed :open {filenames}
at the Miller REPL prompt.</pre> <h2>VERBS</h2>
 <h3>altkv</h3> <pre>Usage: mlr altkv [options]
Given fields with values of the form a,b,c,d,e,f emits a=b,c=d,e=f pairs.
Options:
-h|--help Show this message.</pre> <h3>bar</h3> <pre>Usage: mlr bar [options]
Replaces a numeric field with a number of asterisks, allowing for cheesy
bar plots. These align best with --opprint or --oxtab output format.
Options:
-f   {a,b,c}      Field names to convert to bars.
--lo {lo}         Lower-limit value for min-width bar: default '0.000000'.
--hi {hi}         Upper-limit value for max-width bar: default '100.000000'.
-w   {n}          Bar-field width: default '40'.
--auto            Automatically computes limits, ignoring --lo and --hi.
                  Holds all records in memory before producing any output.
-c   {character}  Fill character: default '*'.
-x   {character}  Out-of-bounds character: default '#'.
-b   {character}  Blank character: default '.'.
Nominally the fill, out-of-bounds, and blank characters will be strings of length 1.
However you can make them all longer if you so desire.
-h|--help Show this message.</pre> <h3>bootstrap</h3> <pre>Usage: mlr bootstrap [options]
Emits an n-sample, with replacement, of the input records.
See also mlr sample and mlr shuffle.
Options:
 -n Number of samples to output. Defaults to number of input records.
    Must be non-negative.
-h|--help Show this message.</pre> <h3>case</h3> <pre>Usage: mlr case [options]
Uppercases strings in record keys and/or values.
Options:
-k  Case only keys, not keys and values.
-v  Case only values, not keys and values.
-f  {a,b,c} Specify which field names to case (default: all)
-u  Convert to uppercase
-l  Convert to lowercase
-s  Convert to sentence case (capitalize first letter)
-t  Convert to title case (capitalize words)
-h|--help Show this message.</pre> <h3>cat</h3> <pre>Usage: mlr cat [options]
Passes input records directly to output. Most useful for format conversion.
Options:
-n         Prepend field &quot;n&quot; to each record with record-counter starting at 1.
-N {name}  Prepend field {name} to each record with record-counter starting at 1.
-g {a,b,c} Optional group-by-field names for counters, e.g. a,b,c
--filename Prepend current filename to each record.
--filenum  Prepend current filenum (1-up) to each record.
-h|--help Show this message.</pre> <h3>check</h3> <pre>Usage: mlr check [options]
Consumes records without printing any output,
Useful for doing a well-formatted check on input data.
with the exception that warnings are printed to stderr.
Current checks are:
* Data are parseable
* If any key is the empty string
Options:
-h|--help Show this message.</pre> <h3>clean-whitespace</h3> <pre>Usage: mlr clean-whitespace [options]
For each record, for each field in the record, whitespace-cleans the keys and/or
values. Whitespace-cleaning entails stripping leading and trailing whitespace,
and replacing multiple whitespace with singles. For finer-grained control,
please see the DSL functions lstrip, rstrip, strip, collapse_whitespace,
and clean_whitespace.
Options:
-k|--keys-only    Do not touch values.
-v|--values-only  Do not touch keys.
It is an error to specify -k as well as -v -- to clean keys and values,
leave off -k as well as -v.
-h|--help Show this message.</pre> <h3>count-distinct</h3> <pre>Usage: mlr count-distinct [options]
Prints number of records having distinct values for specified field names.
Same as uniq -c.
Options:
-f {a,b,c}    Field names for distinct count.
-x {a,b,c}    Field names to exclude for distinct count: use each record's others instead.
-n            Show only the number of distinct values. Not compatible with -u.
-o {name}     Field name for output count. Default &quot;count&quot;.
              Ignored with -u.
-u            Do unlashed counts for multiple field names. With -f a,b and
              without -u, computes counts for distinct combinations of a
              and b field values. With -f a,b and with -u, computes counts
              for distinct a field values and counts for distinct b field
              values separately.</pre> <h3>count</h3> <pre>Usage: mlr count [options]
Prints number of records, optionally grouped by distinct values for specified field names.
Options:
-g {a,b,c} Optional group-by-field names for counts, e.g. a,b,c
-n {n} Show only the number of distinct values. Not interesting without -g.
-o {name} Field name for output-count. Default &quot;count&quot;.
-h|--help Show this message.</pre> <h3>count-similar</h3> <pre>Usage: mlr count-similar [options]
Ingests all records, then emits each record augmented by a count of
the number of other records having the same group-by field values.
Options:
-g {a,b,c} Group-by-field names for counts, e.g. a,b,c
-o {name} Field name for output-counts. Defaults to &quot;count&quot;.
-h|--help Show this message.</pre> <h3>cut</h3> <pre>Usage: mlr cut [options]
Passes through input records with specified fields included/excluded.
Options:
 -f {a,b,c} Comma-separated field names for cut, e.g. a,b,c.
 -o Retain fields in the order specified here in the argument list.
    Default is to retain them in the order found in the input data.
 -x|--complement  Exclude, rather than include, field names specified by -f.
 -r Treat field names as regular expressions. &quot;ab&quot;, &quot;a.*b&quot; will
   match any field name containing the substring &quot;ab&quot; or matching
   &quot;a.*b&quot;, respectively; anchors of the form &quot;^ab$&quot;, &quot;^a.*b$&quot; may
   be used.
-h|--help Show this message.
Examples:
  mlr cut -f hostname,status
  mlr cut -x -f hostname,status
  mlr cut -r -f '^status$,sda[0-9]'
  mlr cut -r -f '^status$,&quot;sda[0-9]&quot;'
  mlr cut -r -f '^status$,&quot;sda[0-9]&quot;i' (this is case-insensitive)</pre> <h3>decimate</h3> <pre>Usage: mlr decimate [options]
Passes through one of every n records, optionally by category.
Options:
 -b Decimate by printing first of every n.
 -e Decimate by printing last of every n (default).
 -g {a,b,c} Optional group-by-field names for decimate counts, e.g. a,b,c.
 -n {n} Decimation factor (default 10).
-h|--help Show this message.</pre> <h3>fill-down</h3> <pre>Usage: mlr fill-down [options]
If a given record has a missing value for a given field, fill that from
the corresponding value from a previous record, if any.
By default, a 'missing' field either is absent, or has the empty-string value.
With -a, a field is 'missing' only if it is absent.
Options:
 --all Operate on all fields in the input.
 -a|--only-if-absent If a given record has a missing value for a given field,
     fill that from the corresponding value from a previous record, if any.
     By default, a 'missing' field either is absent, or has the empty-string value.
     With -a, a field is 'missing' only if it is absent.
 -f  Field names for fill-down.
 -h|--help Show this message.</pre> <h3>fill-empty</h3> <pre>Usage: mlr fill-empty [options]
Fills empty-string fields with specified fill-value.
Options:
-v {string} Fill-value: defaults to &quot;N/A&quot;
-S          Don't infer type -- so '-v 0' would fill string 0 not int 0.</pre> <h3>filter</h3> <pre>Usage: mlr filter [options] {DSL expression}
Lets you use a domain-specific language to programmatically filter which
stream records will be output.
See also: https://miller.readthedocs.io/en/latest/reference-verbs
Options:
-f {file name} File containing a DSL expression (see examples below). If the filename
   is a directory, all *.mlr files in that directory are loaded.
-e {expression} You can use this after -f to add an expression. Example use
   case: define functions/subroutines in a file you specify with -f, then call
   them with an expression you specify with -e.
(If you mix -e and -f then the expressions are evaluated in the order encountered.
Since the expression pieces are simply concatenated, please be sure to use intervening
semicolons to separate expressions.)
-s name=value: Predefines out-of-stream variable @name to have
    Thus mlr put -s foo=97 '$column += @foo' is like
    mlr put 'begin {@foo = 97} $column += @foo'.
    The value part is subject to type-inferencing.
    May be specified more than once, e.g. -s name1=value1 -s name2=value2.
    Note: the value may be an environment variable, e.g. -s sequence=$SEQUENCE
-x (default false) Prints records for which {expression} evaluates to false, not true,
   i.e. invert the sense of the filter expression.
-q Does not include the modified record in the output stream.
   Useful for when all desired output is in begin and/or end blocks.
-S and -F: There are no-ops in Miller 6 and above, since now type-inferencing is done
   by the record-readers before filter/put is executed. Supported as no-op pass-through
   flags for backward compatibility.
-h|--help Show this message.
Parser-info options:
-w Print warnings about things like uninitialized variables.
-W Same as -w, but exit the process if there are any warnings.
-p Prints the expressions's AST (abstract syntax tree), which gives full
  transparency on the precedence and associativity rules of Miller's grammar,
  to stdout.
-d Like -p but uses a parenthesized-expression format for the AST.
-D Like -d but with output all on one line.
-E Echo DSL expression before printing parse-tree
-v Same as -E -p.
-X Exit after parsing but before stream-processing. Useful with -v/-d/-D, if you
   only want to look at parser information.
Records will pass the filter depending on the last bare-boolean statement in
the DSL expression. That can be the result of &lt;, ==, &gt;, etc., the return value of a function call
which returns boolean, etc.
Examples:
  mlr --csv --from example.csv filter '$color == &quot;red&quot;'
  mlr --csv --from example.csv filter '$color == &quot;red&quot; &amp;&amp; flag == true'
More example filter expressions:
  First record in each file:
    'FNR == 1'
  Subsampling:
    'urand() &lt; 0.001'
  Compound booleans:
    '$color != &quot;blue&quot; &amp;&amp; $value &gt; 4.2'
    '($x &lt; 0.5 &amp;&amp; $y &lt; 0.5) || ($x &gt; 0.5 &amp;&amp; $y &gt; 0.5)'
  Regexes with case-insensitive flag
    '($name =~ &quot;^sys.*east$&quot;) || ($name =~ &quot;^dev.[0-9]+&quot;i)'
  Assignments, then bare-boolean filter statement:
    '$ab = $a+$b; $cd = $c+$d; $ab != $cd'
  Bare-boolean filter statement within a conditional:
    'if (NR &lt; 100) {
      $x &gt; 0.3;
    } else {
      $x &gt; 0.002;
    }
    '
  Using 'any' higher-order function to see if $index is 10, 20, or 30:
    'any([10,20,30], func(e) {return $index == e})'
See also https://miller.readthedocs.io/reference-dsl for more context.</pre> <h3>flatten</h3> <pre>Usage: mlr flatten [options]
Flattens multi-level maps to single-level ones. Example: field with name 'a'
and value '{&quot;b&quot;: { &quot;c&quot;: 4 }}' becomes name 'a.b.c' and value 4.
Options:
-f Comma-separated list of field names to flatten (default all).
-s Separator, defaulting to mlr --flatsep value.
-h|--help Show this message.</pre> <h3>format-values</h3> <pre>Usage: mlr format-values [options]
Applies format strings to all field values, depending on autodetected type.
* If a field value is detected to be integer, applies integer format.
* Else, if a field value is detected to be float, applies float format.
* Else, applies string format.
Note: this is a low-keystroke way to apply formatting to many fields. To get
finer control, please see the fmtnum function within the mlr put DSL.
Note: this verb lets you apply arbitrary format strings, which can produce
undefined behavior and/or program crashes.  See your system's &quot;man printf&quot;.
Options:
-i {integer format} Defaults to &quot;%d&quot;.
                    Examples: &quot;%06lld&quot;, &quot;%08llx&quot;.
                    Note that Miller integers are long long so you must use
                    formats which apply to long long, e.g. with ll in them.
                    Undefined behavior results otherwise.
-f {float format}   Defaults to &quot;%f&quot;.
                    Examples: &quot;%8.3lf&quot;, &quot;%.6le&quot;.
                    Note that Miller floats are double-precision so you must
                    use formats which apply to double, e.g. with l[efg] in them.
                    Undefined behavior results otherwise.
-s {string format}  Defaults to &quot;%s&quot;.
                    Examples: &quot;_%s&quot;, &quot;%08s&quot;.
                    Note that you must use formats which apply to string, e.g.
                    with s in them. Undefined behavior results otherwise.
-n                  Coerce field values autodetected as int to float, and then
                    apply the float format.</pre> <h3>fraction</h3> <pre>Usage: mlr fraction [options]
For each record's value in specified fields, computes the ratio of that
value to the sum of values in that field over all input records.
E.g. with input records  x=1  x=2  x=3  and  x=4, emits output records
x=1,x_fraction=0.1  x=2,x_fraction=0.2  x=3,x_fraction=0.3  and  x=4,x_fraction=0.4
Note: this is internally a two-pass algorithm: on the first pass it retains
input records and accumulates sums; on the second pass it computes quotients
and emits output records. This means it produces no output until all input is read.
Options:
-f {a,b,c}    Field name(s) for fraction calculation
-g {d,e,f}    Optional group-by-field name(s) for fraction counts
-p            Produce percents [0..100], not fractions [0..1]. Output field names
              end with &quot;_percent&quot; rather than &quot;_fraction&quot;
-c            Produce cumulative distributions, i.e. running sums: each output
              value folds in the sum of the previous for the specified group
              E.g. with input records  x=1  x=2  x=3  and  x=4, emits output records
              x=1,x_cumulative_fraction=0.1  x=2,x_cumulative_fraction=0.3
              x=3,x_cumulative_fraction=0.6  and  x=4,x_cumulative_fraction=1.0</pre> <h3>gap</h3> <pre>Usage: mlr gap [options]
Emits an empty record every n records, or when certain values change.
Options:
Emits an empty record every n records, or when certain values change.
-g {a,b,c} Print a gap whenever values of these fields (e.g. a,b,c) changes.
-n {n} Print a gap every n records.
One of -f or -g is required.
-n is ignored if -g is present.
-h|--help Show this message.</pre> <h3>grep</h3> <pre>Usage: mlr grep [options] {regular expression}
Passes through records which match the regular expression.
Options:
-i  Use case-insensitive search.
-v  Invert: pass through records which do not match the regex.
-a  Only grep for values, not keys and values.
-h|--help Show this message.
Note that &quot;mlr filter&quot; is more powerful, but requires you to know field names.
By contrast, &quot;mlr grep&quot; allows you to regex-match the entire record. It does this
by formatting each record in memory as DKVP (or NIDX, if -a is supplied), using
OFS &quot;,&quot; and OPS &quot;=&quot;, and matching the resulting line against the regex specified
here. In particular, the regex is not applied to the input stream: if you have
CSV with header line &quot;x,y,z&quot; and data line &quot;1,2,3&quot; then the regex will be
matched, not against either of these lines, but against the DKVP line
&quot;x=1,y=2,z=3&quot;.  Furthermore, not all the options to system grep are supported,
and this command is intended to be merely a keystroke-saver. To get all the
features of system grep, you can do
  &quot;mlr --odkvp ... | grep ... | mlr --idkvp ...&quot;</pre> <h3>group-by</h3> <pre>Usage: mlr group-by [options] {comma-separated field names}
Outputs records in batches having identical values at specified field names.Options:
-h|--help Show this message.</pre> <h3>group-like</h3> <pre>Usage: mlr group-like [options]
Outputs records in batches having identical field names.
Options:
-h|--help Show this message.</pre> <h3>gsub</h3> <pre>Usage: mlr gsub [options]
Replaces old string with new string in specified field(s), with regex support
for the old string and handling multiple matches, like the `gsub` DSL function.
The replacement string supports C-style backslash escapes such as \n, \t,
and \x1f. Write \\ to get a literal backslash.
See also the `sub` and `ssub` verbs.
Options:
-f {a,b,c}  Field names to convert.
-r {regex}  Regular expression for field names to convert.
-a          Convert all fields.
-h|--help   Show this message.</pre> <h3>having-fields</h3> <pre>Usage: mlr having-fields [options]
Conditionally passes through records depending on each record's field names.
Options:
  --at-least      {comma-separated names}
  --which-are     {comma-separated names}
  --at-most       {comma-separated names}
  --all-matching  {regular expression}
  --any-matching  {regular expression}
  --none-matching {regular expression}
Examples:
  mlr having-fields --which-are amount,status,owner
  mlr having-fields --any-matching 'sda[0-9]'
  mlr having-fields --any-matching '&quot;sda[0-9]&quot;'
  mlr having-fields --any-matching '&quot;sda[0-9]&quot;i' (this is case-insensitive)</pre> <h3>head</h3> <pre>Usage: mlr head [options]
Passes through the first n records, optionally by category.
Without -g, ceases consuming more input (i.e. is fast) when n records have been read.
Options:
-g {a,b,c} Optional group-by-field names for head counts, e.g. a,b,c.
-n {n} Head-count to print. Default 10.
-h|--help Show this message.</pre> <h3>histogram</h3> <pre>Just a histogram. Input values &lt; lo or &gt; hi are not counted.
Usage: mlr histogram [options]
-f {a,b,c}    Value-field names for histogram counts
--lo {lo}     Histogram low value
--hi {hi}     Histogram high value
--nbins {n}   Number of histogram bins. Defaults to 20.
--auto        Automatically computes limits, ignoring --lo and --hi.
              Holds all values in memory before producing any output.
-o {prefix}   Prefix for output field name. Default: no prefix.
-h|--help Show this message.</pre> <h3>json-parse</h3> <pre>Usage: mlr json-parse [options]
Tries to convert string field values to parsed JSON, e.g. &quot;[1,2,3]&quot; -&gt; [1,2,3].
Options:
-f {...} Comma-separated list of field names to json-parse (default all).
-k       If supplied, then on parse fail for any cell, keep the (unparsable)
         input value for the cell.
-h|--help Show this message.</pre> <h3>json-stringify</h3> <pre>Usage: mlr json-stringify [options]
Produces string field values from field-value data, e.g. [1,2,3] -&gt; &quot;[1,2,3]&quot;.
Options:
-f {...} Comma-separated list of field names to json-parse (default all).
--jvstack Produce multi-line JSON output.
--no-jvstack Produce single-line JSON output per record (default).
-h|--help Show this message.</pre> <h3>join</h3> <pre>Usage: mlr join [options]
Joins records from specified left file name with records from all file names
at the end of the Miller argument list.
Functionality is essentially the same as the system &quot;join&quot; command, but for
record streams.
Options:
  -f {left file name}
  -j {a,b,c}   Comma-separated join-field names for output
  -l {a,b,c}   Comma-separated join-field names for left input file;
               defaults to -j values if omitted.
  -r {a,b,c}   Comma-separated join-field names for right input file(s);
               defaults to -j values if omitted.
  --lk|--left-keep-field-names {a,b,c} If supplied, this means keep only the specified field
               names from the left file. Automatically includes the join-field name(s). Helpful
               for when you only want a limited subset of information from the left file.
               Tip: you can use --lk &quot;&quot;: this means the left file becomes solely a row-selector
               for the input files.
  --lp {text}  Additional prefix for non-join output field names from
               the left file
  --rp {text}  Additional prefix for non-join output field names from
               the right file(s)
  --np         Do not emit paired records
  --ul         Emit unpaired records from the left file
  --ur         Emit unpaired records from the right file(s)
  -s|--sorted-input  Require sorted input: records must be sorted
               lexically by their join-field names, else not all records will
               be paired. The only likely use case for this is with a left
               file which is too big to fit into system memory otherwise.
  -u           Enable unsorted input. (This is the default even without -u.)
               In this case, the entire left file will be loaded into memory.
  --prepipe {command} As in main input options; see mlr --help for details.
               If you wish to use a prepipe command for the main input as well
               as here, it must be specified there as well as here.
  --prepipex {command} Likewise.
File-format options default to those for the right file names on the Miller
argument list, but may be overridden for the left file as follows. Please see
the main &quot;mlr --help&quot; for more information on syntax for these arguments:
  -i {one of csv,dkvp,nidx,pprint,xtab}
  --irs {record-separator character}
  --ifs {field-separator character}
  --ips {pair-separator character}
  --repifs
  --implicit-csv-header
  --implicit-tsv-header
  --no-implicit-csv-header
  --no-implicit-tsv-header
For example, if you have 'mlr --csv ... join -l foo ... ' then the left-file format will
be specified CSV as well unless you override with 'mlr --csv ... join --ijson -l foo' etc.
Likewise, if you have 'mlr --csv --implicit-csv-header ...' then the join-in file will be
expected to be headerless as well unless you put '--no-implicit-csv-header' after 'join'.
Please use &quot;mlr --usage-separator-options&quot; for information on specifying separators.
Please see https://miller.readthedocs.io/en/latest/reference-verbs#join for more information
including examples.</pre> <h3>label</h3> <pre>Usage: mlr label [options] {new1,new2,new3,...}
Given n comma-separated names, renames the first n fields of each record to
have the respective name. (Fields past the nth are left with their original
names.) Particularly useful with --inidx or --implicit-csv-header, to give
useful names to otherwise integer-indexed fields.
Options:
-h|--help Show this message.</pre> <h3>latin1-to-utf8</h3> <pre>Usage: mlr latin1-to-utf8, with no options.
Recursively converts record strings from Latin-1 to UTF-8.
For field-level control, please see the latin1_to_utf8 DSL function.
Options:
-h|--help Show this message.</pre> <h3>least-frequent</h3> <pre>Usage: mlr least-frequent [options]
Shows the least frequently occurring distinct values for specified field names.
The first entry is the statistical anti-mode; the remaining are runners-up.
Options:
-f {one or more comma-separated field names}. Required flag.
-n {count}. Optional flag defaulting to 10.
-b          Suppress counts; show only field values.
-o {name}   Field name for output count. Default &quot;count&quot;.
See also &quot;mlr most-frequent&quot;.</pre> <h3>merge-fields</h3> <pre>Usage: mlr merge-fields [options]
Computes univariate statistics for each input record, accumulated across
specified fields.
Options:
-a {sum,count,...}  Names of accumulators. One or more of:
  count    Count instances of fields
  null_count Count number of empty-string/JSON-null instances per field
  distinct_count Count number of distinct values per field
  mode     Find most-frequently-occurring values for fields; first-found wins tie
  antimode Find least-frequently-occurring values for fields; first-found wins tie
  sum      Compute sums of specified fields
  mean     Compute averages (sample means) of specified fields
  mad      Compute mean absolute deviation
  var      Compute sample variance of specified fields
  stddev   Compute sample standard deviation of specified fields
  meaneb   Estimate error bars for averages (assuming no sample autocorrelation)
  skewness Compute sample skewness of specified fields
  kurtosis Compute sample kurtosis of specified fields
  min      Compute minimum values of specified fields
  max      Compute maximum values of specified fields
  minlen   Compute minimum string-lengths of specified fields
  maxlen   Compute maximum string-lengths of specified fields
-f {a,b,c}  Value-field names on which to compute statistics. Requires -o.
-r {a,b,c}  Regular expressions for value-field names on which to compute
            statistics. Requires -o.
-c {a,b,c}  Substrings for collapse mode. All fields which have the same names
            after removing substrings will be accumulated together. Please see
            examples below.
-i          Use interpolated percentiles, like R's type=7; default like type=1.
            Not sensical for string-valued fields.
-o {name}   Output field basename for -f/-r.
-k          Keep the input fields which contributed to the output statistics;
            the default is to omit them.
String-valued data make sense unless arithmetic on them is required,
e.g. for sum, mean, interpolated percentiles, etc. In case of mixed data,
numbers are less than strings.
Example input data: &quot;a_in_x=1,a_out_x=2,b_in_y=4,b_out_x=8&quot;.
Example: mlr merge-fields -a sum,count -f a_in_x,a_out_x -o foo
  produces &quot;b_in_y=4,b_out_x=8,foo_sum=3,foo_count=2&quot; since &quot;a_in_x,a_out_x&quot; are
  summed over.
Example: mlr merge-fields -a sum,count -r in_,out_ -o bar
  produces &quot;bar_sum=15,bar_count=4&quot; since all four fields are summed over.
Example: mlr merge-fields -a sum,count -c in_,out_
  produces &quot;a_x_sum=3,a_x_count=2,b_y_sum=4,b_y_count=1,b_x_sum=8,b_x_count=1&quot;
  since &quot;a_in_x&quot; and &quot;a_out_x&quot; both collapse to &quot;a_x&quot;, &quot;b_in_y&quot; collapses to
  &quot;b_y&quot;, and &quot;b_out_x&quot; collapses to &quot;b_x&quot;.</pre> <h3>most-frequent</h3> <pre>Usage: mlr most-frequent [options]
Shows the most frequently occurring distinct values for specified field names.
The first entry is the statistical mode; the remaining are runners-up.
Options:
-f {one or more comma-separated field names}. Required flag.
-n {count}. Optional flag defaulting to 10.
-b          Suppress counts; show only field values.
-o {name}   Field name for output count. Default &quot;count&quot;.
See also &quot;mlr least-frequent&quot;.</pre> <h3>nest</h3> <pre>Usage: mlr nest [options]
Explodes specified field values into separate fields/records, or reverses this.
Options:
  --explode,--implode   One is required.
  --values,--pairs      One is required.
  --across-records,--across-fields One is required.
  -f {field name}       Required.
  -r {field names}      Like -f but treat arguments as a regular expression. Match all
                        field names and operate on each in record order. Example: `-r '^[xy]$`'.
  --nested-fs {string}  Defaults to &quot;;&quot;. Field separator for nested values.
  --nested-ps {string}  Defaults to &quot;:&quot;. Pair separator for nested key-value pairs.
  --evar {string}       Shorthand for --explode --values --across-records --nested-fs {string}
  --ivar {string}       Shorthand for --implode --values --across-records --nested-fs {string}
Please use &quot;mlr --usage-separator-options&quot; for information on specifying separators.
Examples:
  mlr nest --explode --values --across-records -f x
  with input record &quot;x=a;b;c,y=d&quot; produces output records
    &quot;x=a,y=d&quot;
    &quot;x=b,y=d&quot;
    &quot;x=c,y=d&quot;
  Use --implode to do the reverse.
  mlr nest --explode --values --across-fields -f x
  with input record &quot;x=a;b;c,y=d&quot; produces output records
    &quot;x_1=a,x_2=b,x_3=c,y=d&quot;
  Use --implode to do the reverse.
  mlr nest --explode --pairs --across-records -f x
  with input record &quot;x=a:1;b:2;c:3,y=d&quot; produces output records
    &quot;a=1,y=d&quot;
    &quot;b=2,y=d&quot;
    &quot;c=3,y=d&quot;
  mlr nest --explode --pairs --across-fields -f x
  with input record &quot;x=a:1;b:2;c:3,y=d&quot; produces output records
    &quot;a=1,b=2,c=3,y=d&quot;
Notes:
* With --pairs, --implode doesn't make sense since the original field name has
  been lost.
* The combination &quot;--implode --values --across-records&quot; is non-streaming:
  no output records are produced until all input records have been read. In
  particular, this means it won't work in `tail -f` contexts. But all other flag
  combinations result in streaming (`tail -f` friendly) data processing.
  If input is coming from `tail -f`, be sure to use `--records-per-batch 1`.
* It's up to you to ensure that the nested-fs is distinct from your data's IFS:
  e.g. by default the former is semicolon and the latter is comma.
See also mlr reshape.</pre> <h3>nothing</h3> <pre>Usage: mlr nothing [options]
Drops all input records. Useful for testing, or after tee/print/etc. have
produced other output.
Options:
-h|--help Show this message.</pre> <h3>put</h3> <pre>Usage: mlr put [options] {DSL expression}
Lets you use a domain-specific language to programmatically alter stream records.
See also: https://miller.readthedocs.io/en/latest/reference-verbs
Options:
-f {file name} File containing a DSL expression (see examples below). If the filename
   is a directory, all *.mlr files in that directory are loaded.
-e {expression} You can use this after -f to add an expression. Example use
   case: define functions/subroutines in a file you specify with -f, then call
   them with an expression you specify with -e.
(If you mix -e and -f then the expressions are evaluated in the order encountered.
Since the expression pieces are simply concatenated, please be sure to use intervening
semicolons to separate expressions.)
-s name=value: Predefines out-of-stream variable @name to have
    Thus mlr put -s foo=97 '$column += @foo' is like
    mlr put 'begin {@foo = 97} $column += @foo'.
    The value part is subject to type-inferencing.
    May be specified more than once, e.g. -s name1=value1 -s name2=value2.
    Note: the value may be an environment variable, e.g. -s sequence=$SEQUENCE
-x (default false) Prints records for which {expression} evaluates to false, not true,
   i.e. invert the sense of the filter expression.
-q Does not include the modified record in the output stream.
   Useful for when all desired output is in begin and/or end blocks.
-S and -F: There are no-ops in Miller 6 and above, since now type-inferencing is done
   by the record-readers before filter/put is executed. Supported as no-op pass-through
   flags for backward compatibility.
-h|--help Show this message.
Parser-info options:
-w Print warnings about things like uninitialized variables.
-W Same as -w, but exit the process if there are any warnings.
-p Prints the expressions's AST (abstract syntax tree), which gives full
  transparency on the precedence and associativity rules of Miller's grammar,
  to stdout.
-d Like -p but uses a parenthesized-expression format for the AST.
-D Like -d but with output all on one line.
-E Echo DSL expression before printing parse-tree
-v Same as -E -p.
-X Exit after parsing but before stream-processing. Useful with -v/-d/-D, if you
   only want to look at parser information.
Examples:
  mlr --from example.csv put '$qr = $quantity * $rate'
More example put expressions:
  If-statements:
    'if ($flag == true) { $quantity *= 10}'
    'if ($x &gt; 0.0) { $y=log10($x); $z=sqrt($y) } else {$y = 0.0; $z = 0.0}'
  Newly created fields can be read after being written:
    '$new_field = $index**2; $qn = $quantity * $new_field'
  Regex-replacement:
    '$name = sub($name, &quot;http.*com&quot;i, &quot;&quot;)'
  Regex-capture:
	'if ($a =~ &quot;([a-z]+)_([0-9]+)&quot;) { $b = &quot;left_\1&quot;; $c = &quot;right_\2&quot; }'
  Built-in variables:
    '$filename = FILENAME'
  Aggregations (use mlr put -q):
    '@sum += $x; end {emit @sum}'
    '@sum[$shape] += $quantity; end {emit @sum, &quot;shape&quot;}'
    '@sum[$shape][$color] += $x; end {emit @sum, &quot;shape&quot;, &quot;color&quot;}'
    '
      @min = min(@min,$x);
      @max=max(@max,$x);
      end{emitf @min, @max}
    '
See also https://miller.readthedocs.io/reference-dsl for more context.</pre> <h3>regularize</h3> <pre>Usage: mlr regularize [options]
Outputs records sorted lexically ascending by keys.
Options:
-h|--help Show this message.</pre> <h3>remove-empty-columns</h3> <pre>Usage: mlr remove-empty-columns [options]
Omits fields which are empty on every input row. Non-streaming.
Options:
-h|--help Show this message.</pre> <h3>rename</h3> <pre>Usage: mlr rename [options] {old1,new1,old2,new2,...}
Renames specified fields.
Options:
-r         Treat old field  names as regular expressions. &quot;ab&quot;, &quot;a.*b&quot;
           will match any field name containing the substring &quot;ab&quot; or
           matching &quot;a.*b&quot;, respectively; anchors of the form &quot;^ab$&quot;,
           &quot;^a.*b$&quot; may be used. New field names may be plain strings,
           or may contain capture groups of the form &quot;\1&quot; through
           &quot;\9&quot;. Wrapping the regex in double quotes is optional, but
           is required if you wish to follow it with 'i' to indicate
           case-insensitivity.
-g         Do global replacement within each field name rather than
           first-match replacement.
-h|--help Show this message.
Examples:
mlr rename old_name,new_name
mlr rename old_name_1,new_name_1,old_name_2,new_name_2
mlr rename -r 'Date_[0-9]+,Date'  Rename all such fields to be &quot;Date&quot;
mlr rename -r '&quot;Date_[0-9]+&quot;,Date' Same
mlr rename -r 'Date_([0-9]+).*,\1' Rename all such fields to be of the form 20151015
mlr rename -r '&quot;name&quot;i,Name'       Rename &quot;name&quot;, &quot;Name&quot;, &quot;NAME&quot;, etc. to &quot;Name&quot;</pre> <h3>reorder</h3> <pre>Usage: mlr reorder [options]
Moves specified names to start of record, or end of record.
Options:
-e Put specified field names at record end: default is to put them at record start.
-f {a,b,c} Field names to reorder.
-r        Treat field names as regular expressions. Matched fields are moved
          to start or end in record order. Example: -r '^YYY,^XXX' puts all
          YYY- and XXX-prefixed fields first (in record order), then the rest.
-b {x}     Put field names specified with -f before field name specified by {x},
           if any. If {x} isn't present in a given record, the specified fields
           will not be moved.
-a {x}     Put field names specified with -f after field name specified by {x},
           if any. If {x} isn't present in a given record, the specified fields
           will not be moved.
-h|--help Show this message.
Examples:
mlr reorder    -f a,b sends input record &quot;d=4,b=2,a=1,c=3&quot; to &quot;a=1,b=2,d=4,c=3&quot;.
mlr reorder -e -f a,b sends input record &quot;d=4,b=2,a=1,c=3&quot; to &quot;d=4,c=3,a=1,b=2&quot;.
mlr reorder -r '^YYY,^XXX' puts YYY- and XXX-prefixed fields first (record order), then rest.</pre> <h3>repeat</h3> <pre>Usage: mlr repeat [options]
Copies input records to output records multiple times.
Options must be exactly one of the following:
-n {repeat count}  Repeat each input record this many times.
-f {field name}    Same, but take the repeat count from the specified
                   field name of each input record.
-h|--help Show this message.
Example:
  echo x=0 | mlr repeat -n 4 then put '$x=urand()'
produces:
 x=0.488189
 x=0.484973
 x=0.704983
 x=0.147311
Example:
  echo a=1,b=2,c=3 | mlr repeat -f b
produces:
  a=1,b=2,c=3
  a=1,b=2,c=3
Example:
  echo a=1,b=2,c=3 | mlr repeat -f c
produces:
  a=1,b=2,c=3
  a=1,b=2,c=3
  a=1,b=2,c=3</pre> <h3>reshape</h3> <pre>Usage: mlr reshape [options]
Wide-to-long options:
  -i {input field names}   -o {key-field name,value-field name}
  -r {input field regex} -o {key-field name,value-field name}
  These pivot/reshape the input data such that the input fields are removed
  and separate records are emitted for each key/value pair.
  Note: if you have multiple regexes, please specify them using multiple -r,
  since regexes can contain commas within them.
  Note: this works with tail -f and produces output records for each input
  record seen.  If input is coming from `tail -f`, be sure to use
  `--records-per-batch 1`.
Long-to-wide options:
  -s {key-field name,value-field name}
  These pivot/reshape the input data to undo the wide-to-long operation.
  Note: this does not work with tail -f; it produces output records only after
  all input records have been read.
Examples:
  Input file &quot;wide.txt&quot;:
    time       X           Y
    2009-01-01 0.65473572  2.4520609
    2009-01-02 -0.89248112 0.2154713
    2009-01-03 0.98012375  1.3179287
  mlr --pprint reshape -i X,Y -o item,value wide.txt
    time       item value
    2009-01-01 X    0.65473572
    2009-01-01 Y    2.4520609
    2009-01-02 X    -0.89248112
    2009-01-02 Y    0.2154713
    2009-01-03 X    0.98012375
    2009-01-03 Y    1.3179287
  mlr --pprint reshape -r '[A-Z]' -o item,value wide.txt
    time       item value
    2009-01-01 X    0.65473572
    2009-01-01 Y    2.4520609
    2009-01-02 X    -0.89248112
    2009-01-02 Y    0.2154713
    2009-01-03 X    0.98012375
    2009-01-03 Y    1.3179287
  Input file &quot;long.txt&quot;:
    time       item value
    2009-01-01 X    0.65473572
    2009-01-01 Y    2.4520609
    2009-01-02 X    -0.89248112
    2009-01-02 Y    0.2154713
    2009-01-03 X    0.98012375
    2009-01-03 Y    1.3179287
  mlr --pprint reshape -s item,value long.txt
    time       X           Y
    2009-01-01 0.65473572  2.4520609
    2009-01-02 -0.89248112 0.2154713
    2009-01-03 0.98012375  1.3179287
See also mlr nest.</pre> <h3>sample</h3> <pre>Usage: mlr sample [options]
Reservoir sampling (subsampling without replacement), optionally by category.
See also mlr bootstrap and mlr shuffle.
Options:
-g {a,b,c} Optional: group-by-field names for samples, e.g. a,b,c.
-k {k} Required: number of records to output in total, or by group if using -g.
-h|--help Show this message.</pre> <h3>sec2gmtdate</h3> <pre>Usage: ../c/mlr sec2gmtdate {comma-separated list of field names}
Replaces a numeric field representing seconds since the epoch with the
corresponding GMT year-month-day timestamp; leaves non-numbers as-is.
This is nothing more than a keystroke-saver for the sec2gmtdate function:
  ../c/mlr sec2gmtdate time1,time2
is the same as
  ../c/mlr put '$time1=sec2gmtdate($time1);$time2=sec2gmtdate($time2)'</pre> <h3>sec2gmt</h3> <pre>Usage: mlr sec2gmt [options] {comma-separated list of field names}
Replaces a numeric field representing seconds since the epoch with the
corresponding GMT timestamp; leaves non-numbers as-is. This is nothing
more than a keystroke-saver for the sec2gmt function:
  mlr sec2gmt time1,time2
is the same as
  mlr put '$time1 = sec2gmt($time1); $time2 = sec2gmt($time2)'
Options:
-1 through -9: format the seconds using 1..9 decimal places, respectively.
--millis Input numbers are treated as milliseconds since the epoch.
--micros Input numbers are treated as microseconds since the epoch.
--nanos  Input numbers are treated as nanoseconds since the epoch.
-h|--help Show this message.</pre> <h3>seqgen</h3> <pre>Usage: mlr seqgen [options]
Passes input records directly to output. Most useful for format conversion.
Produces a sequence of counters.  Discards the input record stream. Produces
output as specified by the options
Options:
-f {name} (default &quot;i&quot;) Field name for counters.
--start {value} (default 1) Inclusive start value.
--step {value} (default 1) Step value.
--stop {value} (default 100) Inclusive stop value.
-h|--help Show this message.
Start, stop, and/or step may be floating-point. Output is integer if start,
stop, and step are all integers. Step may be negative. It may not be zero
unless start == stop.</pre> <h3>shuffle</h3> <pre>Usage: mlr shuffle [options]
Outputs records randomly permuted. No output records are produced until
all input records are read. See also mlr bootstrap and mlr sample.
Options:
-h|--help Show this message.</pre> <h3>skip-trivial-records</h3> <pre>Usage: mlr skip-trivial-records [options]
Passes through all records except those with zero fields,
or those for which all fields have empty value.
Options:
-h|--help Show this message.</pre> <h3>sort</h3> <pre>Usage: mlr sort {flags}
Sorts records primarily by the first specified field, secondarily by the second
field, and so on.  (Any records not having all specified sort keys will appear
at the end of the output, in the order they were encountered, regardless of the
specified sort order.) The sort is stable: records that compare equal will sort
in the order they were encountered in the input record stream.
Options:
-f  {comma-separated field names}  Lexical ascending
-r  {comma-separated field names}  Lexical descending
-c  {comma-separated field names}  Case-folded lexical ascending
-cr {comma-separated field names}  Case-folded lexical descending
-n  {comma-separated field names}  Numerical ascending; nulls sort last
-nf {comma-separated field names}  Same as -n
-nr {comma-separated field names}  Numerical descending; nulls sort first
-t  {comma-separated field names}  Natural ascending
-b                                 Move sort fields to start of record, as in reorder -b
-tr|-rt {comma-separated field names}  Natural descending
-h|--help Show this message.
Example:
  mlr sort -f a,b -nr x,y,z
which is the same as:
  mlr sort -f a -f b -nr x -nr y -nr z</pre> <h3>sort-within-records</h3> <pre>Usage: mlr sort-within-records [options]
Outputs records sorted lexically ascending by keys.
Options:
-f {names}   Sort only these keys; others preserve record order.
-r {regex}   Sort only keys matching this regex; others preserve record order.
             Example: -r '^[xy]' sorts keys starting with x or y.
             With no regex argument, -r recursively sorts subobjects/submaps
             (e.g. for JSON input), or combines with -f to treat names as regex.
-n           Sort field names naturally (e.g. 2 before 12). Combines with -f/-r.
-h|--help    Show this message.</pre> <h3>sparsify</h3> <pre>Usage: mlr sparsify [options]
Unsets fields for which the key is the empty string (or, optionally, another
specified value). Only makes sense with output format not being CSV or TSV.
Options:
-s {filler string} What values to remove. Defaults to the empty string.
-f {a,b,c} Specify field names to be operated on; any other fields won't be
           modified. The default is to modify all fields.
-h|--help  Show this message.
Example: if input is a=1,b=,c=3 then output is a=1,c=3.</pre> <h3>split</h3> <pre>Usage: mlr split [options] {filename}
Options:
-n {n}:      Cap file sizes at N records.
-m {m}:      Produce M files, round-robining records among them.
-g {a,b,c}:  Write separate files with records having distinct values for fields named a,b,c.
Exactly one  of -m, -n, or -g must be supplied.
--prefix {p} Specify filename prefix; default &quot;split&quot;.
--suffix {s} Specify filename suffix; default is from mlr output format, e.g. &quot;csv&quot;.
--folder {f} Specify output directory; default is current directory.
-a           Append to existing file(s), if any, rather than overwriting.
-v           Send records along to downstream verbs as well as splitting to files.
-e           Do NOT URL-escape names of output files.
-j {J}       Use string J to join filename parts; default &quot;_&quot;.
-h|--help    Show this message.
Any of the output-format command-line flags (see mlr -h). For example, using
  mlr --icsv --from myfile.csv split --ojson -n 1000
the input is CSV, but the output files are JSON.
Examples: Suppose myfile.csv has 1,000,000 records.
100 output files, 10,000 records each. First 10,000 records in split_1.csv, next in split_2.csv, etc.
  mlr --csv --from myfile.csv split -n 10000
10 output files, 100,000 records each. Records 1,11,21,etc in split_1.csv, records 2,12,22, etc in split_2.csv, etc.
  mlr --csv --from myfile.csv split -m 10
Same, but with JSON output.
  mlr --csv --from myfile.csv split -m 10 -o json
Same but instead of split_1.csv, split_2.csv, etc. there are test_1.dat, test_2.dat, etc.
  mlr --csv --from myfile.csv split -m 10 --prefix test --suffix dat
Same, but written to the /tmp/ directory.
  mlr --csv --from myfile.csv split -m 10 --prefix /tmp/test --suffix dat
Or using --folder:
  mlr --csv --from myfile.csv split -m 10 --folder /tmp --prefix test --suffix dat
If the shape field has values triangle and square, then there will be split_triangle.csv and split_square.csv.
  mlr --csv --from myfile.csv split -g shape
If the color field has values yellow and green, and the shape field has values triangle and square,
then there will be split_yellow_triangle.csv, split_yellow_square.csv, etc.
  mlr --csv --from myfile.csv split -g color,shape
See also the &quot;tee&quot; DSL function which lets you do more ad-hoc customization.</pre> <h3>ssub</h3> <pre>Usage: mlr ssub [options]
Replaces old string with new string in specified field(s), without regex support for
the old string, like the `ssub` DSL function.
Both the search and replacement strings support C-style backslash escapes such
as \n, \t, and \x1f. Write \\ to get a literal backslash.
See also the `gsub` and `sub` verbs.
Options:
-f {a,b,c}  Field names to convert.
-r {regex}  Regular expression for field names to convert.
-a          Convert all fields.
-h|--help   Show this message.</pre> <h3>stats1</h3> <pre>Usage: mlr stats1 [options]
Computes univariate statistics for one or more given fields, accumulated across
the input record stream.
Options:
-a {sum,count,...} Names of accumulators: one or more of:
  median   This is the same as p50
  p10 p25.2 p50 p98 p100 etc.
  count    Count instances of fields
  null_count Count number of empty-string/JSON-null instances per field
  distinct_count Count number of distinct values per field
  mode     Find most-frequently-occurring values for fields; first-found wins tie
  antimode Find least-frequently-occurring values for fields; first-found wins tie
  sum      Compute sums of specified fields
  mean     Compute averages (sample means) of specified fields
  mad      Compute mean absolute deviation
  var      Compute sample variance of specified fields
  stddev   Compute sample standard deviation of specified fields
  meaneb   Estimate error bars for averages (assuming no sample autocorrelation)
  skewness Compute sample skewness of specified fields
  kurtosis Compute sample kurtosis of specified fields
  min      Compute minimum values of specified fields
  max      Compute maximum values of specified fields
  minlen   Compute minimum string-lengths of specified fields
  maxlen   Compute maximum string-lengths of specified fields
-f {a,b,c}     Value-field names on which to compute statistics
--fr {regex}   Regex for value-field names on which to compute statistics
               (compute statistics on values in all field names matching regex
--fx {regex}   Inverted regex for value-field names on which to compute statistics
               (compute statistics on values in all field names not matching regex)
-g {d,e,f}     Optional group-by-field names
--gr {regex}   Regex for optional group-by-field names
               (group by values in field names matching regex)
--gx {regex}   Inverted regex for optional group-by-field names
               (group by values in field names not matching regex)
--grfx {regex} Shorthand for --gr {regex} --fx {that same regex}
-i             Use interpolated percentiles, like R's type=7; default like type=1.
               Not sensical for string-valued fields.\n&quot;);
-s             Print iterative stats. Useful in tail -f contexts, in which
               case please avoid pprint-format output since end of input
               stream will never be seen. Likewise, if input is coming from `tail -f`
               be sure to use `--records-per-batch 1`.
-h|--help      Show this message.
Example: mlr stats1 -a min,p10,p50,p90,max -f value -g size,shape
Example: mlr stats1 -a count,mode -f size
Example: mlr stats1 -a count,mode -f size -g shape
Example: mlr stats1 -a count,mode --fr '^[a-h].*$' --gr '^k.*$'
        This computes count and mode statistics on all field names beginning
         with a through h, grouped by all field names starting with k.
Notes:
* p50 and median are synonymous.
* min and max output the same results as p0 and p100, respectively, but use
  less memory.
* String-valued data make sense unless arithmetic on them is required,
  e.g. for sum, mean, interpolated percentiles, etc. In case of mixed data,
  numbers are less than strings.
* count and mode allow text input; the rest require numeric input.
  In particular, 1 and 1.0 are distinct text for count and mode.
* When there are mode ties, the first-encountered datum wins.</pre> <h3>stats2</h3> <pre>Usage: mlr stats2 [options]
Computes bivariate statistics for one or more given field-name pairs,
accumulated across the input record stream.
-a {linreg-ols,corr,...}  Names of accumulators: one or more of:
  linreg-ols Linear regression using ordinary least squares
  linreg-pca Linear regression using principal component analysis
  r2       Quality metric for linreg-ols (linreg-pca emits its own)
  logireg  Logistic regression
  corr     Sample correlation
  cov      Sample covariance
  covx     Sample-covariance matrix
-f {a,b,c,d}   Value-field name-pairs on which to compute statistics.
               There must be an even number of names.
-g {e,f,g}     Optional group-by-field names.
-v             Print additional output for linreg-pca.
-s             Print iterative stats. Useful in tail -f contexts, in which
               case please avoid pprint-format output since end of input
               stream will never be seen. Likewise, if input is coming from
               `tail -f`, be sure to use `--records-per-batch 1`.
--fit          Rather than printing regression parameters, applies them to
               the input data to compute new fit fields. All input records are
               held in memory until end of input stream. Has effect only for
               linreg-ols, linreg-pca, and logireg.
Only one of -s or --fit may be used.
Example: mlr stats2 -a linreg-pca -f x,y
Example: mlr stats2 -a linreg-ols,r2 -f x,y -g size,shape
Example: mlr stats2 -a corr -f x,y</pre> <h3>step</h3> <pre>Usage: mlr step [options]
Computes values dependent on earlier/later records, optionally grouped by category.
Options:
-a {delta,rsum,...} Names of steppers: comma-separated, one or more of:
  counter    Count instances of field(s) between successive records
  delta      Compute differences in field(s) between successive records
  ewma       Exponentially weighted moving average over successive records
  from-first Compute differences in field(s) from first record
  ratio      Compute ratios in field(s) between successive records
  rprod      Compute running products of field(s) between successive records
  rsum       Compute running sums of field(s) between successive records
  shift      Alias for shift_lag
  shift_lag  Include value(s) in field(s) from the previous record, if any
  shift_lead Include value(s) in field(s) from the next record, if any
  slwin      Sliding-window averages over m records back and n forward. E.g. slwin_7_2 for 7 back and 2 forward.
-f {a,b,c}   Value-field names on which to compute statistics
-g {d,e,f}   Optional group-by-field names
-F           Computes integerable things (e.g. counter) in floating point.
             As of Miller 6 this happens automatically, but the flag is accepted
             as a no-op for backward compatibility with Miller 5 and below.
-d {x,y,z}   Weights for EWMA. 1 means current sample gets all weight (no
             smoothing), near under 1 is light smoothing, near over 0 is
             heavy smoothing. Multiple weights may be specified, e.g.
             &quot;mlr step -a ewma -f sys_load -d 0.01,0.1,0.9&quot;. Default if omitted
             is &quot;-d 0.5&quot;.
-o {a,b,c}   Custom suffixes for EWMA output fields. If omitted, these default to
             the -d values. If supplied, the number of -o values must be the same
             as the number of -d values.
-h|--help   Show this message.
Examples:
  mlr step -a rsum -f request_size
  mlr step -a delta -f request_size -g hostname
  mlr step -a ewma -d 0.1,0.9 -f x,y
  mlr step -a ewma -d 0.1,0.9 -o smooth,rough -f x,y
  mlr step -a ewma -d 0.1,0.9 -o smooth,rough -f x,y -g group_name
  mlr step -a slwin_9_0,slwin_0_9 -f x
Please see https://miller.readthedocs.io/en/latest/reference-verbs.html#filter or
https://en.wikipedia.org/wiki/Moving_average#Exponential_moving_average
for more information on EWMA.</pre> <h3>sub</h3> <pre>Usage: mlr sub [options]
Replaces old string with new string in specified field(s), with regex support
for the old string and not handling multiple matches, like the `sub` DSL function.
The replacement string supports C-style backslash escapes such as \n, \t,
and \x1f. Write \\ to get a literal backslash.
See also the `gsub` and `ssub` verbs.
Options:
-f {a,b,c}  Field names to convert.
-r {regex}  Regular expression for field names to convert.
-a          Convert all fields.
-h|--help   Show this message.</pre> <h3>summary</h3> <pre>Usage: mlr summary [options]
Show summary statistics about the input data.
All summarizers:
  field_type      string, int, etc. -- if a column has mixed types, all encountered types are printed
  count           +1 for every instance of the field across all records in the input record stream
  null_count      count of field values either empty string or JSON null
  distinct_count  count of distinct values for the field
  mode            most-frequently-occurring value for the field
  sum             sum of field values
  mean            mean of the field values
  stddev          standard deviation of the field values
  var             variance of the field values
  skewness        skewness of the field values
  minlen          length of shortest string representation for the field
  maxlen          length of longest string representation for the field
  min             minimum field value
  p25             first-quartile field value
  median          median field value
  p75             third-quartile field value
  max             maximum field value
  iqr             interquartile range: p75 - p25
  lof             lower outer fence: p25 - 3.0 * iqr
  lif             lower inner fence: p25 - 1.5 * iqr
  uif             upper inner fence: p75 + 1.5 * iqr
  uof             upper outer fence: p75 + 3.0 * iqr
Default summarizers:
  field_type count mean min max null_count distinct_count
Notes:
* min, p25, median, p75, and max work for strings as well as numbers
* Distinct-counts are computed on string representations -- so 4.1 and 4.10 are counted as distinct here.
* If the mode is not unique in the input data, the first-encountered value is reported as the mode.
Options:
-a {mean,sum,etc.} Use only the specified summarizers.
-x {mean,sum,etc.} Use all summarizers, except the specified ones.
--all              Use all available summarizers.
--transpose        Show output with field names as column names..
-h|--help Show this message.</pre> <h3>surv</h3> <pre>Usage: mlr surv -d {duration-field} -s {status-field}
Estimate Kaplan-Meier survival curve (right-censored).
Options:
  -d {field}   Name of duration field (time-to-event or censoring).
  -s {field}   Name of status field (0=censored, 1=event).
  -h, --help   Show this message.</pre> <h3>tac</h3> <pre>Usage: mlr tac [options]
Prints records in reverse order from the order in which they were encountered.
Options:
-h|--help Show this message.</pre> <h3>tail</h3> <pre>Usage: mlr tail [options]
Passes through the last n records, optionally by category.
Options:
-g {a,b,c} Optional group-by-field names for head counts, e.g. a,b,c.
-n {n} Head-count to print. Default 10.
-h|--help Show this message.</pre> <h3>tee</h3> <pre>Usage: mlr tee [options] {filename}
Options:
-a    Append to existing file, if any, rather than overwriting.
-p    Treat filename as a pipe-to command.
Any of the output-format command-line flags (see mlr -h). Example: using
  mlr --icsv --opprint put '...' then tee --ojson ./mytap.dat then stats1 ...
the input is CSV, the output is pretty-print tabular, but the tee-file output
is written in JSON format.
-h|--help Show this message.</pre> <h3>template</h3> <pre>Usage: mlr template [options]
Places input-record fields in the order specified by list of column names.
If the input record is missing a specified field, it will be filled with the fill-with.
If the input record possesses an unspecified field, it will be discarded.
Options:
 -f {a,b,c} Comma-separated field names for template, e.g. a,b,c.
 -t {filename} CSV file whose header line will be used for template.
--fill-with {filler string}  What to fill absent fields with. Defaults to the empty string.
-h|--help Show this message.
Example:
* Specified fields are a,b,c.
* Input record is c=3,a=1,f=6.
* Output record is a=1,b=,c=3.</pre> <h3>top</h3> <pre>Usage: mlr top [options]
-f {a,b,c}    Value-field names for top counts.
-g {d,e,f}    Optional group-by-field names for top counts.
-n {count}    How many records to print per category; default 1.
-a            Print all fields for top-value records; default is
              to print only value and group-by fields. Requires a single
              value-field name only.
--min         Print top smallest values; default is top largest values.
-F            Keep top values as floats even if they look like integers.
-o {name}     Field name for output indices. Default &quot;top_idx&quot;.
              This is ignored if -a is used.
Prints the n records with smallest/largest values at specified fields,
optionally by category. If -a is given, then the top records are emitted
with the same fields as they appeared in the input. Without -a, only fields
from -f, fields from -g, and the top-index field are emitted. For more information
please see https://miller.readthedocs.io/en/latest/reference-verbs#top</pre> <h3>utf8-to-latin1</h3> <pre>Usage: mlr utf8-to-latin1, with no options.
Recursively converts record strings from Latin-1 to UTF-8.
For field-level control, please see the utf8_to_latin1 DSL function.
Options:
-h|--help Show this message.</pre> <h3>unflatten</h3> <pre>Usage: mlr unflatten [options]
Reverses flatten. Example: field with name 'a.b.c' and value 4
becomes name 'a' and value '{&quot;b&quot;: { &quot;c&quot;: 4 }}'.
Options:
-f {a,b,c} Comma-separated list of field names to unflatten (default all).
-s {string} Separator, defaulting to mlr --flatsep value.
-h|--help Show this message.</pre> <h3>uniq</h3> <pre>Usage: mlr uniq [options]
Prints distinct values for specified field names. With -c, same as
count-distinct. For uniq, -f is a synonym for -g.
Options:
-g {d,e,f}    Group-by-field names for uniq counts.
-x {a,b,c}    Field names to exclude for uniq: use each record's others instead.
-c            Show repeat counts in addition to unique values.
-n            Show only the number of distinct values.
-o {name}     Field name for output count. Default &quot;count&quot;.
-a            Output each unique record only once. Incompatible with -g.
              With -c, produces unique records, with repeat counts for each.
              With -n, produces only one record which is the unique-record count.
              With neither -c nor -n, produces unique records.</pre> <h3>unspace</h3> <pre>Usage: mlr unspace [options]
Replaces spaces in record keys and/or values with _. This is helpful for PPRINT output.
Options:
-f {x}    Replace spaces with specified filler character.
-k        Unspace only keys, not keys and values.
-v        Unspace only values, not keys and values.
-h|--help Show this message.</pre> <h3>unsparsify</h3> <pre>Usage: mlr unsparsify [options]
Prints records with the union of field names over all input records.
For field names absent in a given record but present in others, fills in
a value. This verb retains all input before producing any output.
Options:
--fill-with {filler string}  What to fill absent fields with. Defaults to
                             the empty string.
-f {a,b,c} Specify field names to be operated on. Any other fields won't be
           modified, and operation will be streaming.
-h|--help  Show this message.
Example: if the input is two records, one being 'a=1,b=2' and the other
being 'b=3,c=4', then the output is the two records 'a=1,b=2,c=' and
’a=,b=3,c=4'.</pre> <h2>FUNCTIONS FOR FILTER/PUT</h2>
 <h3>abs</h3> <pre> (class=math #args=1) Absolute value.</pre> <h3>acos</h3> <pre> (class=math #args=1) Inverse trigonometric cosine.</pre> <h3>acosh</h3> <pre> (class=math #args=1) Inverse hyperbolic cosine.</pre> <h3>antimode</h3> <pre> (class=stats #args=1) Returns the least frequently occurring value in an array or map. Returns error for non-array/non-map types. Values are stringified for comparison, so for example string &quot;1&quot; and integer 1 are not distinct. In cases of ties, first-found wins.
Examples:
antimode([3,3,4,4,4]) is 3
antimode([3,3,4,4]) is 3</pre> <h3>any</h3> <pre> (class=higher-order-functions #args=2) Given a map or array as first argument and a function as second argument, yields a boolean true if the argument function returns true for any array/map element, false otherwise. For arrays, the function should take one argument, for array element; for maps, it should take two, for map-element key and value. In either case it should return a boolean.
Examples:
Array example: any([10,20,30], func(e) {return $index == e})
Map example: any({&quot;a&quot;: &quot;foo&quot;, &quot;b&quot;: &quot;bar&quot;}, func(k,v) {return $[k] == v})</pre> <h3>append</h3> <pre> (class=collections #args=2) Appends second argument to end of first argument, which must be an array.</pre> <h3>apply</h3> <pre> (class=higher-order-functions #args=2) Given a map or array as first argument and a function as second argument, applies the function to each element of the array/map. For arrays, the function should take one argument, for array element; it should return a new element. For maps, it should take two arguments, for map-element key and value; it should return a new key-value pair (i.e. a single-entry map).
Examples:
Array example: apply([1,2,3,4,5], func(e) {return e ** 3}) returns [1, 8, 27, 64, 125].
Map example: apply({&quot;a&quot;:1, &quot;b&quot;:3, &quot;c&quot;:5}, func(k,v) {return {toupper(k): v ** 2}}) returns {&quot;A&quot;: 1, &quot;B&quot;:9, &quot;C&quot;: 25}&quot;,</pre> <h3>arrayify</h3> <pre> (class=collections #args=1) Walks through a nested map/array, converting any map with consecutive keys &quot;1&quot;, &quot;2&quot;, ... into an array. Useful to wrap the output of unflatten.</pre> <h3>asin</h3> <pre> (class=math #args=1) Inverse trigonometric sine.</pre> <h3>asinh</h3> <pre> (class=math #args=1) Inverse hyperbolic sine.</pre> <h3>asserting_absent</h3> <pre> (class=typing #args=1) Aborts with an error if is_absent on the argument returns false, else returns its argument.</pre> <h3>asserting_array</h3> <pre> (class=typing #args=1) Aborts with an error if is_array on the argument returns false, else returns its argument.</pre> <h3>asserting_bool</h3> <pre> (class=typing #args=1) Aborts with an error if is_bool on the argument returns false, else returns its argument.</pre> <h3>asserting_boolean</h3> <pre> (class=typing #args=1) Aborts with an error if is_boolean on the argument returns false, else returns its argument.</pre> <h3>asserting_empty</h3> <pre> (class=typing #args=1) Aborts with an error if is_empty on the argument returns false, else returns its argument.</pre> <h3>asserting_empty_map</h3> <pre> (class=typing #args=1) Aborts with an error if is_empty_map on the argument returns false, else returns its argument.</pre> <h3>asserting_error</h3> <pre> (class=typing #args=1) Aborts with an error if is_error on the argument returns false, else returns its argument.</pre> <h3>asserting_float</h3> <pre> (class=typing #args=1) Aborts with an error if is_float on the argument returns false, else returns its argument.</pre> <h3>asserting_int</h3> <pre> (class=typing #args=1) Aborts with an error if is_int on the argument returns false, else returns its argument.</pre> <h3>asserting_map</h3> <pre> (class=typing #args=1) Aborts with an error if is_map on the argument returns false, else returns its argument.</pre> <h3>asserting_nonempty_map</h3> <pre> (class=typing #args=1) Aborts with an error if is_nonempty_map on the argument returns false, else returns its argument.</pre> <h3>asserting_not_array</h3> <pre> (class=typing #args=1) Aborts with an error if is_not_array on the argument returns false, else returns its argument.</pre> <h3>asserting_not_empty</h3> <pre> (class=typing #args=1) Aborts with an error if is_not_empty on the argument returns false, else returns its argument.</pre> <h3>asserting_not_map</h3> <pre> (class=typing #args=1) Aborts with an error if is_not_map on the argument returns false, else returns its argument.</pre> <h3>asserting_not_null</h3> <pre> (class=typing #args=1) Aborts with an error if is_not_null on the argument returns false, else returns its argument.</pre> <h3>asserting_null</h3> <pre> (class=typing #args=1) Aborts with an error if is_null on the argument returns false, else returns its argument.</pre> <h3>asserting_numeric</h3> <pre> (class=typing #args=1) Aborts with an error if is_numeric on the argument returns false, else returns its argument.</pre> <h3>asserting_present</h3> <pre> (class=typing #args=1) Aborts with an error if is_present on the argument returns false, else returns its argument.</pre> <h3>asserting_string</h3> <pre> (class=typing #args=1) Aborts with an error if is_string on the argument returns false, else returns its argument.</pre> <h3>atan</h3> <pre> (class=math #args=1) One-argument arctangent.</pre> <h3>atan2</h3> <pre> (class=math #args=2) Two-argument arctangent.</pre> <h3>atanh</h3> <pre> (class=math #args=1) Inverse hyperbolic tangent.</pre> <h3>bitcount</h3> <pre> (class=arithmetic #args=1) Count of 1-bits.</pre> <h3>boolean</h3> <pre> (class=conversion #args=1) Convert int/float/bool/string to boolean.</pre> <h3>capitalize</h3> <pre> (class=string #args=1) Convert string's first character to uppercase.</pre> <h3>cbrt</h3> <pre> (class=math #args=1) Cube root.</pre> <h3>ceil</h3> <pre> (class=math #args=1) Ceiling: nearest integer at or above.</pre> <h3>clean_whitespace</h3> <pre> (class=string #args=1) Same as collapse_whitespace and strip, followed by type inference.</pre> <h3>collapse_whitespace</h3> <pre> (class=string #args=1) Strip repeated whitespace from string.</pre> <h3>concat</h3> <pre> (class=collections #args=variadic) Returns the array concatenation of the arguments. Non-array arguments are treated as single-element arrays.
Examples:
concat(1,2,3) is [1,2,3]
concat([1,2],3) is [1,2,3]
concat([1,2],[3]) is [1,2,3]</pre> <h3>contains</h3> <pre> (class=string #args=2) Returns true if the first argument contains the second as a substring. This is like saying `index(arg1, arg2) &gt;= 0`but with less keystroking.
Examples:
contains(&quot;abcde&quot;, &quot;e&quot;) gives true
contains(&quot;abcde&quot;, &quot;x&quot;) gives false
contains(12345, 34) gives true
contains(&quot;forêt&quot;, &quot;ê&quot;) gives true</pre> <h3>cos</h3> <pre> (class=math #args=1) Trigonometric cosine.</pre> <h3>cosh</h3> <pre> (class=math #args=1) Hyperbolic cosine.</pre> <h3>count</h3> <pre> (class=stats #args=1) Returns the length of an array or map. Returns error for non-array/non-map types.
Examples:
count([7,8,9]) is 3
count({&quot;a&quot;:7,&quot;b&quot;:8,&quot;c&quot;:9}) is 3</pre> <h3>depth</h3> <pre> (class=collections #args=1) Prints maximum depth of map/array. Scalars have depth 0.</pre> <h3>dhms2fsec</h3> <pre> (class=time #args=1) Recovers floating-point seconds as in dhms2fsec(&quot;5d18h53m20.250000s&quot;) = 500000.250000</pre> <h3>dhms2sec</h3> <pre> (class=time #args=1) Recovers integer seconds as in dhms2sec(&quot;5d18h53m20s&quot;) = 500000</pre> <h3>distinct_count</h3> <pre> (class=stats #args=1) Returns the number of disinct values in an array or map. Returns error for non-array/non-map types. Values are stringified for comparison, so for example string &quot;1&quot; and integer 1 are not distinct.
Examples:
distinct_count([7,8,9,7])  is 3
distinct_count([1,&quot;1&quot;]) is 1
distinct_count([1,1.0]) is 2</pre> <h3>erf</h3> <pre> (class=math #args=1) Error function.</pre> <h3>erfc</h3> <pre> (class=math #args=1) Complementary error function.</pre> <h3>every</h3> <pre> (class=higher-order-functions #args=2) Given a map or array as first argument and a function as second argument, yields a boolean true if the argument function returns true for every array/map element, false otherwise. For arrays, the function should take one argument, for array element; for maps, it should take two, for map-element key and value. In either case it should return a boolean.
Examples:
Array example: every([&quot;a&quot;, &quot;b&quot;, &quot;c&quot;], func(e) {return $[e] &gt;= 0})
Map example: every({&quot;a&quot;: &quot;foo&quot;, &quot;b&quot;: &quot;bar&quot;}, func(k,v) {return $[k] == v})</pre> <h3>exec</h3> <pre> (class=system #args=variadic) '$output = exec( &quot;command&quot;, [&quot;arg1&quot;, &quot;arg2&quot;], {&quot;env&quot;: [&quot;ENV_VAR=ENV_VALUE&quot;, &quot;ENV_VAR2=ENV_VALUE2&quot;], &quot;dir&quot;: &quot;/tmp/run_command_here&quot;, &quot;stdin_string&quot;: &quot;this is input fed to program&quot;, &quot;combined_output&quot;: true )' Run a command via executable, path, args and environment, yielding its stdout minus final carriage return.
Example:
exec(&quot;echo&quot;, [&quot;I don't do&quot;, &quot;$SHELL things&quot;], {&quot;env&quot;: &quot;SHELL=sh&quot;}) outputs &quot;I don't do $SHELL things&quot;</pre> <h3>exp</h3> <pre> (class=math #args=1) Exponential function e**x.</pre> <h3>expm1</h3> <pre> (class=math #args=1) e**x - 1.</pre> <h3>flatten</h3> <pre> (class=collections #args=2,3) Flattens multi-level maps to single-level ones. Useful for nested JSON-like structures for non-JSON file formats like CSV. With two arguments, the first argument is a map (maybe $*) and the second argument is the flatten separator. With three arguments, the first argument is prefix, the second is the flatten separator, and the third argument is a map; flatten($*, &quot;.&quot;) is the same as flatten(&quot;&quot;, &quot;.&quot;, $*). See &quot;Flatten/unflatten: converting between JSON and tabular formats&quot; at https://miller.readthedocs.io for more information.
Examples:
flatten({&quot;a&quot;:[1,2],&quot;b&quot;:3}, &quot;.&quot;) is {&quot;a.1&quot;: 1, &quot;a.2&quot;: 2, &quot;b&quot;: 3}.
flatten(&quot;a&quot;, &quot;.&quot;, {&quot;b&quot;: { &quot;c&quot;: 4 }}) is {&quot;a.b.c&quot; : 4}.
flatten(&quot;&quot;, &quot;.&quot;, {&quot;a&quot;: { &quot;b&quot;: 3 }}) is {&quot;a.b&quot; : 3}.</pre> <h3>float</h3> <pre> (class=conversion #args=1) Convert int/float/bool/string to float.</pre> <h3>floor</h3> <pre> (class=math #args=1) Floor: nearest integer at or below.</pre> <h3>fmtifnum</h3> <pre> (class=conversion #args=2) Identical to fmtnum, except returns the first argument as-is if the output would be an error.
Examples:
fmtifnum(3.4, &quot;%.6f&quot;) gives 3.400000&quot;
fmtifnum(&quot;abc&quot;, &quot;%.6f&quot;) gives abc&quot;
$* = fmtifnum($*, &quot;%.6f&quot;) formats numeric fields in the current record, leaving non-numeric ones alone</pre> <h3>fmtnum</h3> <pre> (class=conversion #args=2) Convert int/float/bool to string using printf-style format string (https://pkg.go.dev/fmt), e.g. '$s = fmtnum($n, &quot;%08d&quot;)' or '$t = fmtnum($n, &quot;%.6e&quot;)'. Miller-specific extension: &quot;%_d&quot; and &quot;%_f&quot; for comma-separated thousands. This function recurses on array and map values.
Examples:
$y = fmtnum($x, &quot;%.6f&quot;)
$o = fmtnum($n, &quot;%d&quot;)
$o = fmtnum($n, &quot;%12d&quot;)
$y = fmtnum($x, &quot;%.6_f&quot;)
$o = fmtnum($n, &quot;%_d&quot;)
$o = fmtnum($n, &quot;%12_d&quot;)</pre> <h3>fold</h3> <pre> (class=higher-order-functions #args=3) Given a map or array as first argument and a function as second argument, accumulates entries into a final output -- for example, sum or product. For arrays, the function should take two arguments, for accumulated value and array element. For maps, it should take four arguments, for accumulated key and value, and map-element key and value; it should return the updated accumulator as a new key-value pair (i.e. a single-entry map). The start value for the accumulator is taken from the third argument.
Examples:
Array example: fold([1,2,3,4,5], func(acc,e) {return acc + e**3}, 10000) returns 10225.
Map example: fold({&quot;a&quot;:1, &quot;b&quot;:3, &quot;c&quot;: 5}, func(acck,accv,ek,ev) {return {&quot;sum&quot;: accv+ev**2}}, {&quot;sum&quot;:10000}) returns 10035.</pre> <h3>format</h3> <pre> (class=string #args=variadic) Using first argument as format string, interpolate remaining arguments in place of each &quot;{}&quot; in the format string. Too-few arguments are treated as the empty string; too-many arguments are discarded.
Examples:
format(&quot;{}:{}:{}&quot;, 1,2)     gives &quot;1:2:&quot;.
format(&quot;{}:{}:{}&quot;, 1,2,3)   gives &quot;1:2:3&quot;.
format(&quot;{}:{}:{}&quot;, 1,2,3,4) gives &quot;1:2:3&quot;.</pre> <h3>fsec2dhms</h3> <pre> (class=time #args=1) Formats floating-point seconds as in fsec2dhms(500000.25) = &quot;5d18h53m20.250000s&quot;</pre> <h3>fsec2hms</h3> <pre> (class=time #args=1) Formats floating-point seconds as in fsec2hms(5000.25) = &quot;01:23:20.250000&quot;</pre> <h3>get_keys</h3> <pre> (class=collections #args=1) Returns array of keys of map or array</pre> <h3>get_values</h3> <pre> (class=collections #args=1) Returns array of values of map or array -- in the latter case, returns a copy of the array</pre> <h3>gmt2localtime</h3> <pre> (class=time #args=1,2) Convert from a GMT-time string to a local-time string. Consulting $TZ unless second argument is supplied.
Examples:
gmt2localtime(&quot;1999-12-31T22:00:00Z&quot;) = &quot;2000-01-01 00:00:00&quot; with TZ=&quot;Asia/Istanbul&quot;
gmt2localtime(&quot;1999-12-31T22:00:00Z&quot;, &quot;Asia/Istanbul&quot;) = &quot;2000-01-01 00:00:00&quot;</pre> <h3>gmt2nsec</h3> <pre> (class=time #args=1) Parses GMT timestamp as integer nanoseconds since the epoch.
Example:
gmt2nsec(&quot;2001-02-03T04:05:06Z&quot;) = 981173106000000000</pre> <h3>gmt2sec</h3> <pre> (class=time #args=1) Parses GMT timestamp as integer seconds since the epoch.
Example:
gmt2sec(&quot;2001-02-03T04:05:06Z&quot;) = 981173106</pre> <h3>gssub</h3> <pre> (class=string #args=3) Like gsub but does no regexing. No characters are special.
Example:
gssub(&quot;ab.d.fg&quot;, &quot;.&quot;, &quot;X&quot;) gives &quot;abXdXfg&quot;</pre> <h3>gsub</h3> <pre> (class=string #args=3) '$name = gsub($name, &quot;old&quot;, &quot;new&quot;)': replace all, with support for regular expressions. Capture groups \1 through \9 in the new part are matched from (...) in the old part, and must be used within the same call to gsub -- they don't persist for subsequent DSL statements. See also =~ and regextract. See also &quot;Regular expressions&quot; at https://miller.readthedocs.io.
Examples:
gsub(&quot;ababab&quot;, &quot;ab&quot;, &quot;XY&quot;) gives &quot;XYXYXY&quot;
gsub(&quot;abc.def&quot;, &quot;.&quot;, &quot;X&quot;) gives &quot;XXXXXXX&quot;
gsub(&quot;abc.def&quot;, &quot;\.&quot;, &quot;X&quot;) gives &quot;abcXdef&quot;
gsub(&quot;abcdefg&quot;, &quot;[ce]&quot;, &quot;X&quot;) gives &quot;abXdXfg&quot;
gsub(&quot;prefix4529:suffix8567&quot;, &quot;(....ix)([0-9]+)&quot;, &quot;[\1 : \2]&quot;) gives &quot;[prefix : 4529]:[suffix : 8567]&quot;</pre> <h3>haskey</h3> <pre> (class=collections #args=2) True/false if map has/hasn't key, e.g. 'haskey($*, &quot;a&quot;)' or 'haskey(mymap, mykey)', or true/false if array index is in bounds / out of bounds. Error if 1st argument is not a map or array. Note -n..-1 alias to 1..n in Miller arrays.</pre> <h3>hasvalue</h3> <pre> (class=collections #args=2) True/false if map/array has/hasn't value, e.g. 'hasvalue($*, &quot;a&quot;)' or 'hasvalue(myarray, myvalue)', returns true if the value is present in the collection. Error if 1st argument is not a map or array.</pre> <h3>hexfmt</h3> <pre> (class=conversion #args=1) Convert int to hex string, e.g. 255 to &quot;0xff&quot;.</pre> <h3>hms2fsec</h3> <pre> (class=time #args=1) Recovers floating-point seconds as in hms2fsec(&quot;01:23:20.250000&quot;) = 5000.250000</pre> <h3>hms2sec</h3> <pre> (class=time #args=1) Recovers integer seconds as in hms2sec(&quot;01:23:20&quot;) = 5000</pre> <h3>hostname</h3> <pre> (class=system #args=0) Returns the hostname as a string.</pre> <h3>index</h3> <pre> (class=string #args=2) Returns the index (1-based) of the second argument within the first. Returns -1 if the second argument isn't a substring of the first. Stringifies non-string inputs. Uses UTF-8 encoding to count characters, not bytes.
Examples:
index(&quot;abcde&quot;, &quot;e&quot;) gives 5
index(&quot;abcde&quot;, &quot;x&quot;) gives -1
index(12345, 34) gives 3
index(&quot;forêt&quot;, &quot;t&quot;) gives 5</pre> <h3>int</h3> <pre> (class=conversion #args=1,2) Convert int/float/bool/string to int. If the second argument is omitted and the first argument is a string, base is inferred from the first argument's prefix. If the second argument is provided and the first argument is a string, the second argument is used as the base. If the second argument is provided and the first argument is not a string, the second argument is ignored.
Examples:
int(&quot;345&quot;) gives decimal 345 (base-10/decimal input is inferred)
int(&quot;0xff&quot;) gives decimal 255 (base-16/hexadecimal input is inferred)
int(&quot;0377&quot;) gives decimal 255 (base-8/octal input is inferred)
int(&quot;0b11010011&quot;) gives decimal 211 which is hexadecimal 0xd3 (base-2/binary input is inferred)
int(&quot;0377&quot;, 10) gives decimal 377
int(345, 16) gives decimal 345
int(string(345), 16) gives decimal 837</pre> <h3>invqnorm</h3> <pre> (class=math #args=1) Inverse of normal cumulative distribution function. Note that invqorm(urand()) is normally distributed.</pre> <h3>is_absent</h3> <pre> (class=typing #args=1) False if field is present in input, true otherwise</pre> <h3>is_array</h3> <pre> (class=typing #args=1) True if argument is an array.</pre> <h3>is_bool</h3> <pre> (class=typing #args=1) True if field is present with boolean value. Synonymous with is_boolean.</pre> <h3>is_boolean</h3> <pre> (class=typing #args=1) True if field is present with boolean value. Synonymous with is_bool.</pre> <h3>is_empty</h3> <pre> (class=typing #args=1) True if field is present in input with empty string value, false otherwise.</pre> <h3>is_empty_map</h3> <pre> (class=typing #args=1) True if argument is a map which is empty.</pre> <h3>is_error</h3> <pre> (class=typing #args=1) True if if argument is an error, such as taking string length of an integer.</pre> <h3>is_float</h3> <pre> (class=typing #args=1) True if field is present with value inferred to be float</pre> <h3>is_int</h3> <pre> (class=typing #args=1) True if field is present with value inferred to be int</pre> <h3>is_map</h3> <pre> (class=typing #args=1) True if argument is a map.</pre> <h3>is_nan</h3> <pre> (class=typing #args=1) True if the argument is the NaN (not-a-number) floating-point value. Note that NaN has the property that NaN != NaN, so you need 'is_nan(x)' rather than 'x == NaN'.</pre> <h3>is_nonempty_map</h3> <pre> (class=typing #args=1) True if argument is a map which is non-empty.</pre> <h3>is_not_array</h3> <pre> (class=typing #args=1) True if argument is not an array.</pre> <h3>is_not_empty</h3> <pre> (class=typing #args=1) True if field is present in input with non-empty value, false otherwise</pre> <h3>is_not_map</h3> <pre> (class=typing #args=1) True if argument is not a map.</pre> <h3>is_not_null</h3> <pre> (class=typing #args=1) False if argument is null (empty, absent, or JSON null), true otherwise.</pre> <h3>is_null</h3> <pre> (class=typing #args=1) True if argument is null (empty, absent, or JSON null), false otherwise.</pre> <h3>is_numeric</h3> <pre> (class=typing #args=1) True if field is present with value inferred to be int or float</pre> <h3>is_present</h3> <pre> (class=typing #args=1) True if field is present in input, false otherwise.</pre> <h3>is_string</h3> <pre> (class=typing #args=1) True if field is present with string (including empty-string) value</pre> <h3>joink</h3> <pre> (class=conversion #args=2) Makes string from map/array keys. First argument is map/array; second is separator string.
Examples:
joink({&quot;a&quot;:3,&quot;b&quot;:4,&quot;c&quot;:5}, &quot;,&quot;) = &quot;a,b,c&quot;.
joink([1,2,3], &quot;,&quot;) = &quot;1,2,3&quot;.</pre> <h3>joinkv</h3> <pre> (class=conversion #args=3) Makes string from map/array key-value pairs. First argument is map/array; second is pair-separator string; third is field-separator string. Mnemonic: the &quot;=&quot; comes before the &quot;,&quot; in the output and in the arguments to joinkv.
Examples:
joinkv([3,4,5], &quot;=&quot;, &quot;,&quot;) = &quot;1=3,2=4,3=5&quot;
joinkv({&quot;a&quot;:3,&quot;b&quot;:4,&quot;c&quot;:5}, &quot;:&quot;, &quot;;&quot;) = &quot;a:3;b:4;c:5&quot;</pre> <h3>joinv</h3> <pre> (class=conversion #args=2) Makes string from map/array values. First argument is map/array; second is separator string.
Examples:
joinv([3,4,5], &quot;,&quot;) = &quot;3,4,5&quot;
joinv({&quot;a&quot;:3,&quot;b&quot;:4,&quot;c&quot;:5}, &quot;,&quot;) = &quot;3,4,5&quot;</pre> <h3>json_parse</h3> <pre> (class=collections #args=1) Converts value from JSON-formatted string.</pre> <h3>json_stringify</h3> <pre> (class=collections #args=1,2) Converts value to JSON-formatted string. Default output is single-line. With optional second boolean argument set to true, produces multiline output.</pre> <h3>kurtosis</h3> <pre> (class=stats #args=1) Returns the sample kurtosis of values in an array or map. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
kurtosis([4,5,9,10,11]) is -1.6703688</pre> <h3>latin1_to_utf8</h3> <pre> (class=string #args=1) Tries to convert Latin-1-encoded string to UTF-8-encoded string. If argument is array or map, recurses into it.
Examples:
$y = latin1_to_utf8($x)
$* = latin1_to_utf8($*)</pre> <h3>leafcount</h3> <pre> (class=collections #args=1) Counts total number of terminal values in map/array. For single-level map/array, same as length.</pre> <h3>leftpad</h3> <pre> (class=string #args=3) Left-pads first argument to at most the specified length (second, integer argument) using specified pad value (third, string argument). If the first argument is not a string, it will be stringified first.
Examples:
leftpad(&quot;abcdefg&quot;, 10 , &quot;*&quot;) gives &quot;***abcdefg&quot;.
leftpad(&quot;abcdefg&quot;, 10 , &quot;XY&quot;) gives &quot;XYabcdefg&quot;.
leftpad(&quot;1234567&quot;, 10 , &quot;0&quot;) gives &quot;0001234567&quot;.</pre> <h3>length</h3> <pre> (class=collections #args=1) Counts number of top-level entries in array/map. Scalars have length 1.</pre> <h3>localtime2gmt</h3> <pre> (class=time #args=1,2) Convert from a local-time string to a GMT-time string. Consults $TZ unless second argument is supplied.
Examples:
localtime2gmt(&quot;2000-01-01 00:00:00&quot;) = &quot;1999-12-31T22:00:00Z&quot; with TZ=&quot;Asia/Istanbul&quot;
localtime2gmt(&quot;2000-01-01 00:00:00&quot;, &quot;Asia/Istanbul&quot;) = &quot;1999-12-31T22:00:00Z&quot;</pre> <h3>localtime2nsec</h3> <pre> (class=time #args=1,2) Parses local timestamp as integer nanoseconds since the epoch. Consults $TZ environment variable, unless second argument is supplied.
Examples:
localtime2nsec(&quot;2001-02-03 04:05:06&quot;) = 981165906000000000 with TZ=&quot;Asia/Istanbul&quot;
localtime2nsec(&quot;2001-02-03 04:05:06&quot;, &quot;Asia/Istanbul&quot;) = 981165906000000000&quot;</pre> <h3>localtime2sec</h3> <pre> (class=time #args=1,2) Parses local timestamp as integer seconds since the epoch. Consults $TZ environment variable, unless second argument is supplied.
Examples:
localtime2sec(&quot;2001-02-03 04:05:06&quot;) = 981165906 with TZ=&quot;Asia/Istanbul&quot;
localtime2sec(&quot;2001-02-03 04:05:06&quot;, &quot;Asia/Istanbul&quot;) = 981165906&quot;</pre> <h3>log</h3> <pre> (class=math #args=1) Natural (base-e) logarithm.</pre> <h3>log10</h3> <pre> (class=math #args=1) Base-10 logarithm.</pre> <h3>log1p</h3> <pre> (class=math #args=1) log(1-x).</pre> <h3>logifit</h3> <pre> (class=math #args=3) Given m and b from logistic regression, compute fit: $yhat=logifit($x,$m,$b).</pre> <h3>lstrip</h3> <pre> (class=string #args=1) Strip leading whitespace from string.</pre> <h3>madd</h3> <pre> (class=arithmetic #args=3) a + b mod m (integers)</pre> <h3>mapdiff</h3> <pre> (class=collections #args=variadic) With 0 args, returns empty map. With 1 arg, returns copy of arg. With 2 or more, returns copy of arg 1 with all keys from any of remaining argument maps removed.</pre> <h3>mapexcept</h3> <pre> (class=collections #args=variadic) Returns a map with keys from remaining arguments, if any, unset. Remaining arguments can be strings or arrays of string. E.g. 'mapexcept({1:2,3:4,5:6}, 1, 5, 7)' is '{3:4}' and 'mapexcept({1:2,3:4,5:6}, [1, 5, 7])' is '{3:4}'.</pre> <h3>mapselect</h3> <pre> (class=collections #args=variadic) Returns a map with only keys from remaining arguments set. Remaining arguments can be strings or arrays of string. E.g. 'mapselect({1:2,3:4,5:6}, 1, 5, 7)' is '{1:2,5:6}' and 'mapselect({1:2,3:4,5:6}, [1, 5, 7])' is '{1:2,5:6}'.</pre> <h3>mapsum</h3> <pre> (class=collections #args=variadic) With 0 args, returns empty map. With &gt;= 1 arg, returns a map with key-value pairs from all arguments. Rightmost collisions win, e.g. 'mapsum({1:2,3:4},{1:5})' is '{1:5,3:4}'.</pre> <h3>max</h3> <pre> (class=math #args=variadic) Max of n numbers; null loses. The min and max functions also recurse into arrays and maps, so they can be used to get min/max stats on array/map values.</pre> <h3>maxlen</h3> <pre> (class=stats #args=1) Returns the maximum string length of values in an array or map. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
maxlen([&quot;año&quot;, &quot;alto&quot;]) is 4</pre> <h3>md5</h3> <pre> (class=hashing #args=1) MD5 hash.</pre> <h3>mean</h3> <pre> (class=stats #args=1) Returns the arithmetic mean of values in an array or map. Returns empty string AKA void for empty array/map; returns error for non-array/non-map types.
Example:
mean([4,5,7,10]) is 6.5</pre> <h3>meaneb</h3> <pre> (class=stats #args=1) Returns the error bar for arithmetic mean of values in an array or map, assuming the values are independent and identically distributed. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
meaneb([4,5,7,10]) is 1.3228756</pre> <h3>median</h3> <pre> (class=stats #args=1,2) Returns the median of values in an array or map. Returns empty string AKA void for empty array/map; returns error for non-array/non-map types. Please see the percentiles function for information on optional flags, and on performance for large inputs.
Examples:
median([3,4,5,6,9,10]) is 6
median([3,4,5,6,9,10],{&quot;interpolate_linearly&quot;:true}) is 5.5
median([&quot;abc&quot;, &quot;def&quot;, &quot;ghi&quot;, &quot;ghi&quot;]) is &quot;ghi&quot;</pre> <h3>mexp</h3> <pre> (class=arithmetic #args=3) a ** b mod m (integers)</pre> <h3>min</h3> <pre> (class=math #args=variadic) Min of n numbers; null loses. The min and max functions also recurse into arrays and maps, so they can be used to get min/max stats on array/map values.</pre> <h3>minlen</h3> <pre> (class=stats #args=1) Returns the minimum string length of values in an array or map. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
minlen([&quot;año&quot;, &quot;alto&quot;]) is 3</pre> <h3>mmul</h3> <pre> (class=arithmetic #args=3) a * b mod m (integers)</pre> <h3>mode</h3> <pre> (class=stats #args=1) Returns the most frequently occurring value in an array or map. Returns error for non-array/non-map types. Values are stringified for comparison, so for example string &quot;1&quot; and integer 1 are not distinct. In cases of ties, first-found wins.
Examples:
mode([3,3,4,4,4]) is 4
mode([3,3,4,4]) is 3</pre> <h3>msub</h3> <pre> (class=arithmetic #args=3) a - b mod m (integers)</pre> <h3>next</h3> <pre> (class=system #args=0) In mlr script mode only: reads the next record from input. Returns true if a record was read (and sets $* to it), false at end of stream (and $* becomes false).</pre> <h3>nsec2gmt</h3> <pre> (class=time #args=1,2) Formats integer nanoseconds since epoch as GMT timestamp. Leaves non-numbers as-is. With second integer argument n, includes n decimal places for the seconds part.
Examples:
nsec2gmt(1234567890000000000)    = &quot;2009-02-13T23:31:30Z&quot;
nsec2gmt(1234567890123456789)    = &quot;2009-02-13T23:31:30Z&quot;
nsec2gmt(1234567890123456789, 6) = &quot;2009-02-13T23:31:30.123456Z&quot;</pre> <h3>nsec2gmtdate</h3> <pre> (class=time #args=1) Formats integer nanoseconds since epoch as GMT timestamp with year-month-date. Leaves non-numbers as-is.
Example:
sec2gmtdate(1440768801700000000) = &quot;2015-08-28&quot;.</pre> <h3>nsec2localdate</h3> <pre> (class=time #args=1,2) Formats integer nanoseconds since epoch as local timestamp with year-month-date. Leaves non-numbers as-is. Consults $TZ environment variable unless second argument is supplied.
Examples:
nsec2localdate(1440768801700000000) = &quot;2015-08-28&quot; with TZ=&quot;Asia/Istanbul&quot;
nsec2localdate(1440768801700000000, &quot;Asia/Istanbul&quot;) = &quot;2015-08-28&quot;</pre> <h3>nsec2localtime</h3> <pre> (class=time #args=1,2,3) Formats integer nanoseconds since epoch as local timestamp. Consults $TZ environment variable unless third argument is supplied. Leaves non-numbers as-is. With second integer argument n, includes n decimal places for the seconds part
Examples:
nsec2localtime(1234567890000000000)    = &quot;2009-02-14 01:31:30&quot;        with TZ=&quot;Asia/Istanbul&quot;
nsec2localtime(1234567890123456789)    = &quot;2009-02-14 01:31:30&quot;        with TZ=&quot;Asia/Istanbul&quot;
nsec2localtime(1234567890123456789, 6) = &quot;2009-02-14 01:31:30.123456&quot; with TZ=&quot;Asia/Istanbul&quot;
nsec2localtime(1234567890123456789, 6, &quot;Asia/Istanbul&quot;) = &quot;2009-02-14 01:31:30.123456&quot;</pre> <h3>null_count</h3> <pre> (class=stats #args=1) Returns the number of values in an array or map which are empty-string (AKA void) or JSON null. Returns error for non-array/non-map types. Values are stringified for comparison, so for example string &quot;1&quot; and integer 1 are not distinct.
Example:
null_count([&quot;a&quot;, &quot;&quot;, &quot;c&quot;]) is 1</pre> <h3>os</h3> <pre> (class=system #args=0) Returns the operating-system name as a string.</pre> <h3>percentile</h3> <pre> (class=stats #args=2,3) Returns the given percentile of values in an array or map. Returns empty string AKA void for empty array/map; returns error for non-array/non-map types. Please see the percentiles function for information on optional flags, and on performance for large inputs.
Examples:
percentile([3,4,5,6,9,10], 90) is 10
percentile([3,4,5,6,9,10], 90, {&quot;interpolate_linearly&quot;:true}) is 9.5
percentile([&quot;abc&quot;, &quot;def&quot;, &quot;ghi&quot;, &quot;ghi&quot;], 90) is &quot;ghi&quot;</pre> <h3>percentiles</h3> <pre> (class=stats #args=2,3) Returns the given percentiles of values in an array or map. Returns empty string AKA void for empty array/map; returns error for non-array/non-map types. See examples for information on the three option flags.
Examples:
Defaults are to not interpolate linearly, to produce a map keyed by percentile name, and to sort the input before computing percentiles:
  percentiles([3,4,5,6,9,10], [25,75]) is { &quot;25&quot;: 4, &quot;75&quot;: 9 }
  percentiles([&quot;abc&quot;, &quot;def&quot;, &quot;ghi&quot;, &quot;ghi&quot;], [25,75]) is { &quot;25&quot;: &quot;def&quot;, &quot;75&quot;: &quot;ghi&quot; }
Use &quot;output_array_not_map&quot; (or shorthand &quot;oa&quot;) to get the outputs as an array:
  percentiles([3,4,5,6,9,10], [25,75], {&quot;output_array_not_map&quot;:true}) is [4, 9]
Use &quot;interpolate_linearly&quot; (or shorthand &quot;il&quot;) to do linear interpolation -- note this produces error values on string inputs:
  percentiles([3,4,5,6,9,10], [25,75], {&quot;interpolate_linearly&quot;:true}) is { &quot;25&quot;: 4.25, &quot;75&quot;: 8.25 }
The percentiles function always sorts its inputs before computing percentiles. If you know your input is already sorted -- see also the sort_collection function -- then computation will be faster on large input if you pass in &quot;array_is_sorted&quot; (shorthand: &quot;ais&quot;):
  x = [6,5,9,10,4,3]
  percentiles(x, [25,75], {&quot;ais&quot;:true}) gives { &quot;25&quot;: 5, &quot;75&quot;: 4 } which is incorrect
  x = sort_collection(x)
  percentiles(x, [25,75], {&quot;ais&quot;:true}) gives { &quot;25&quot;: 4, &quot;75&quot;: 9 } which is correct
You can also leverage this feature to compute percentiles on a sort of your choosing. For example:
  Non-sorted input:
    x = splitax(&quot;the quick brown fox jumped loquaciously over the lazy dogs&quot;, &quot; &quot;)
    x is: [&quot;the&quot;, &quot;quick&quot;, &quot;brown&quot;, &quot;fox&quot;, &quot;jumped&quot;, &quot;loquaciously&quot;, &quot;over&quot;, &quot;the&quot;, &quot;lazy&quot;, &quot;dogs&quot;]
  Percentiles are taken over the original positions of the words in the array -- &quot;dogs&quot; is last and hence appears as p99:
    percentiles(x, [50, 99], {&quot;oa&quot;:true, &quot;ais&quot;:true}) gives [&quot;loquaciously&quot;, &quot;dogs&quot;]
  With sorting done inside percentiles, &quot;the&quot; is alphabetically last and is therefore the p99:
    percentiles(x, [50, 99], {&quot;oa&quot;:true}) gives [&quot;loquaciously&quot;, &quot;the&quot;]
  With default sorting done outside percentiles, the same:
    x = sort(x) # or x = sort_collection(x)
    x is: [&quot;brown&quot;, &quot;dogs&quot;, &quot;fox&quot;, &quot;jumped&quot;, &quot;lazy&quot;, &quot;loquaciously&quot;, &quot;over&quot;, &quot;quick&quot;, &quot;the&quot;, &quot;the&quot;]
    percentiles(x, [50, 99], {&quot;oa&quot;:true, &quot;ais&quot;:true}) gives [&quot;loquaciously&quot;, &quot;the&quot;]
    percentiles(x, [50, 99], {&quot;oa&quot;:true}) gives [&quot;loquaciously&quot;, &quot;the&quot;]
  Now sorting by word length, &quot;loquaciously&quot; is longest and hence is the p99:
    x = sort(x, func(a,b) { return strlen(a) &lt;=&gt; strlen(b) } )
    x is: [&quot;fox&quot;, &quot;the&quot;, &quot;the&quot;, &quot;dogs&quot;, &quot;lazy&quot;, &quot;over&quot;, &quot;brown&quot;, &quot;quick&quot;, &quot;jumped&quot;, &quot;loquaciously&quot;]
    percentiles(x, [50, 99], {&quot;oa&quot;:true, &quot;ais&quot;:true})
    [&quot;over&quot;, &quot;loquaciously&quot;]</pre> <h3>pow</h3> <pre> (class=arithmetic #args=2) Exponentiation. Same as **, but as a function.</pre> <h3>qnorm</h3> <pre> (class=math #args=1) Normal cumulative distribution function.</pre> <h3>reduce</h3> <pre> (class=higher-order-functions #args=2) Given a map or array as first argument and a function as second argument, accumulates entries into a final output -- for example, sum or product. For arrays, the function should take two arguments, for accumulated value and array element, and return the accumulated element. For maps, it should take four arguments, for accumulated key and value, and map-element key and value; it should return the updated accumulator as a new key-value pair (i.e. a single-entry map). The start value for the accumulator is the first element for arrays, or the first element's key-value pair for maps.
Examples:
Array example: reduce([1,2,3,4,5], func(acc,e) {return acc + e**3}) returns 225.
Map example: reduce({&quot;a&quot;:1, &quot;b&quot;:3, &quot;c&quot;: 5}, func(acck,accv,ek,ev) {return {&quot;sum_of_squares&quot;: accv + ev**2}}) returns {&quot;sum_of_squares&quot;: 35}.</pre> <h3>regextract</h3> <pre> (class=string #args=2) Extracts a substring (the first, if there are multiple matches), matching a regular expression, from the input. Does not use capture groups; see also the =~ operator which does.
Examples:
regextract(&quot;index ab09 file&quot;, &quot;[a-z][a-z][0-9][0-9]&quot;) gives &quot;ab09&quot;
regextract(&quot;index a999 file&quot;, &quot;[a-z][a-z][0-9][0-9]&quot;) gives (absent), which will result in an assignment not happening.</pre> <h3>regextract_or_else</h3> <pre> (class=string #args=3) Like regextract but the third argument is the return value in case the input string (first argument) doesn't match the pattern (second argument).
Examples:
regextract_or_else(&quot;index ab09 file&quot;, &quot;[a-z][a-z][0-9][0-9]&quot;, &quot;nonesuch&quot;) gives &quot;ab09&quot;
regextract_or_else(&quot;index a999 file&quot;, &quot;[a-z][a-z][0-9][0-9]&quot;, &quot;nonesuch&quot;) gives &quot;nonesuch&quot;</pre> <h3>rightpad</h3> <pre> (class=string #args=3) Right-pads first argument to at most the specified length (second, integer argument) using specified pad value (third, string argument). If the first argument is not a string, it will be stringified first.
Examples:
rightpad(&quot;abcdefg&quot;, 10 , &quot;*&quot;) gives &quot;abcdefg***&quot;.
rightpad(&quot;abcdefg&quot;, 10 , &quot;XY&quot;) gives &quot;abcdefgXY&quot;.
rightpad(&quot;1234567&quot;, 10 , &quot;0&quot;) gives &quot;1234567000&quot;.</pre> <h3>round</h3> <pre> (class=math #args=1) Round to nearest integer.</pre> <h3>roundm</h3> <pre> (class=math #args=2) Round to nearest multiple of m: roundm($x,$m) is the same as round($x/$m)*$m.</pre> <h3>rstrip</h3> <pre> (class=string #args=1) Strip trailing whitespace from string.</pre> <h3>sec2dhms</h3> <pre> (class=time #args=1) Formats integer seconds as in sec2dhms(500000) = &quot;5d18h53m20s&quot;</pre> <h3>sec2gmt</h3> <pre> (class=time #args=1,2) Formats seconds since epoch as GMT timestamp. Leaves non-numbers as-is. With second integer argument n, includes n decimal places for the seconds part.
Examples:
sec2gmt(1234567890)           = &quot;2009-02-13T23:31:30Z&quot;
sec2gmt(1234567890.123456)    = &quot;2009-02-13T23:31:30Z&quot;
sec2gmt(1234567890.123456, 6) = &quot;2009-02-13T23:31:30.123456Z&quot;</pre> <h3>sec2gmtdate</h3> <pre> (class=time #args=1) Formats seconds since epoch (integer part) as GMT timestamp with year-month-date. Leaves non-numbers as-is.
Example:
sec2gmtdate(1440768801.7) = &quot;2015-08-28&quot;.</pre> <h3>sec2hms</h3> <pre> (class=time #args=1) Formats integer seconds as in sec2hms(5000) = &quot;01:23:20&quot;</pre> <h3>sec2localdate</h3> <pre> (class=time #args=1,2) Formats seconds since epoch (integer part) as local timestamp with year-month-date. Leaves non-numbers as-is. Consults $TZ environment variable unless second argument is supplied.
Examples:
sec2localdate(1440768801.7) = &quot;2015-08-28&quot; with TZ=&quot;Asia/Istanbul&quot;
sec2localdate(1440768801.7, &quot;Asia/Istanbul&quot;) = &quot;2015-08-28&quot;</pre> <h3>sec2localtime</h3> <pre> (class=time #args=1,2,3) Formats seconds since epoch (integer part) as local timestamp. Consults $TZ environment variable unless third argument is supplied. Leaves non-numbers as-is. With second integer argument n, includes n decimal places for the seconds part
Examples:
sec2localtime(1234567890)           = &quot;2009-02-14 01:31:30&quot;        with TZ=&quot;Asia/Istanbul&quot;
sec2localtime(1234567890.123456)    = &quot;2009-02-14 01:31:30&quot;        with TZ=&quot;Asia/Istanbul&quot;
sec2localtime(1234567890.123456, 6) = &quot;2009-02-14 01:31:30.123456&quot; with TZ=&quot;Asia/Istanbul&quot;
sec2localtime(1234567890.123456, 6, &quot;Asia/Istanbul&quot;) = &quot;2009-02-14 01:31:30.123456&quot;</pre> <h3>select</h3> <pre> (class=higher-order-functions #args=2) Given a map or array as first argument and a function as second argument, includes each input element in the output if the function returns true. For arrays, the function should take one argument, for array element; for maps, it should take two, for map-element key and value. In either case it should return a boolean.
Examples:
Array example: select([1,2,3,4,5], func(e) {return e &gt;= 3}) returns [3, 4, 5].
Map example: select({&quot;a&quot;:1, &quot;b&quot;:3, &quot;c&quot;:5}, func(k,v) {return v &gt;= 3}) returns {&quot;b&quot;:3, &quot;c&quot;: 5}.</pre> <h3>sgn</h3> <pre> (class=math #args=1) +1, 0, -1 for positive, zero, negative input respectively.</pre> <h3>sha1</h3> <pre> (class=hashing #args=1) SHA1 hash.</pre> <h3>sha256</h3> <pre> (class=hashing #args=1) SHA256 hash.</pre> <h3>sha512</h3> <pre> (class=hashing #args=1) SHA512 hash.</pre> <h3>sin</h3> <pre> (class=math #args=1) Trigonometric sine.</pre> <h3>sinh</h3> <pre> (class=math #args=1) Hyperbolic sine.</pre> <h3>skewness</h3> <pre> (class=stats #args=1) Returns the sample skewness of values in an array or map. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
skewness([4,5,9,10,11]) is -0.2097285</pre> <h3>sort</h3> <pre> (class=higher-order-functions #args=1-2) Given a map or array as first argument and string flags or function as optional second argument, returns a sorted copy of the input. With one argument, sorts array elements with numbers first numerically and then strings lexically, and map elements likewise by map keys. If the second argument is a string, it can contain any of &quot;f&quot; for lexical (&quot;n&quot; is for the above default), &quot;c&quot; for case-folded lexical, or &quot;t&quot; for natural sort order. An additional &quot;r&quot; in that string is for reverse. An additional &quot;v&quot; in that string means sort maps by value, rather than by key. If the second argument is a function, then for arrays it should take two arguments a and b, returning &lt; 0, 0, or &gt; 0 as a &lt; b, a == b, or a &gt; b respectively; for maps the function should take four arguments ak, av, bk, and bv, again returning &lt; 0, 0, or &gt; 0, using a and b's keys and values.
Examples:
Default sorting: sort([3,&quot;A&quot;,1,&quot;B&quot;,22]) returns [1, 3, 20, &quot;A&quot;, &quot;B&quot;].
  Note that this is numbers before strings.
Default sorting: sort([&quot;E&quot;,&quot;a&quot;,&quot;c&quot;,&quot;B&quot;,&quot;d&quot;]) returns [&quot;B&quot;, &quot;E&quot;, &quot;a&quot;, &quot;c&quot;, &quot;d&quot;].
  Note that this is uppercase before lowercase.
Case-folded ascending: sort([&quot;E&quot;,&quot;a&quot;,&quot;c&quot;,&quot;B&quot;,&quot;d&quot;], &quot;c&quot;) returns [&quot;a&quot;, &quot;B&quot;, &quot;c&quot;, &quot;d&quot;, &quot;E&quot;].
Case-folded descending: sort([&quot;E&quot;,&quot;a&quot;,&quot;c&quot;,&quot;B&quot;,&quot;d&quot;], &quot;cr&quot;) returns [&quot;E&quot;, &quot;d&quot;, &quot;c&quot;, &quot;B&quot;, &quot;a&quot;].
Natural sorting: sort([&quot;a1&quot;,&quot;a10&quot;,&quot;a100&quot;,&quot;a2&quot;,&quot;a20&quot;,&quot;a200&quot;], &quot;t&quot;) returns [&quot;a1&quot;, &quot;a2&quot;, &quot;a10&quot;, &quot;a20&quot;, &quot;a100&quot;, &quot;a200&quot;].
Array with function: sort([5,2,3,1,4], func(a,b) {return b &lt;=&gt; a}) returns [5,4,3,2,1].
Map with function: sort({&quot;c&quot;:2,&quot;a&quot;:3,&quot;b&quot;:1}, func(ak,av,bk,bv) {return bv &lt;=&gt; av}) returns {&quot;a&quot;:3,&quot;c&quot;:2,&quot;b&quot;:1}.
Map without function: sort({&quot;c&quot;:2,&quot;a&quot;:3,&quot;b&quot;:1}) returns {&quot;a&quot;:3,&quot;b&quot;:1,&quot;c&quot;:2}.
Map without function: sort({&quot;c&quot;:2,&quot;a&quot;:3,&quot;b&quot;:1}, &quot;v&quot;) returns {&quot;b&quot;:1,&quot;c&quot;:2,&quot;a&quot;:3}.
Map without function: sort({&quot;c&quot;:2,&quot;a&quot;:3,&quot;b&quot;:1}, &quot;vnr&quot;) returns {&quot;a&quot;:3,&quot;c&quot;:2,&quot;b&quot;:1}.</pre> <h3>sort_collection</h3> <pre> (class=stats #args=1) This is a helper function for the percentiles function; please see its online help for details.</pre> <h3>splita</h3> <pre> (class=conversion #args=2) Splits string into array with type inference. First argument is string to split; second is the separator to split on.
Example:
splita(&quot;3,4,5&quot;, &quot;,&quot;) = [3,4,5]</pre> <h3>splitax</h3> <pre> (class=conversion #args=2) Splits string into array without type inference. First argument is string to split; second is the separator to split on.
Example:
splitax(&quot;3,4,5&quot;, &quot;,&quot;) = [&quot;3&quot;,&quot;4&quot;,&quot;5&quot;]</pre> <h3>splitkv</h3> <pre> (class=conversion #args=3) Splits string by separators into map with type inference. First argument is string to split; second argument is pair separator; third argument is field separator.
Example:
splitkv(&quot;a=3,b=4,c=5&quot;, &quot;=&quot;, &quot;,&quot;) = {&quot;a&quot;:3,&quot;b&quot;:4,&quot;c&quot;:5}</pre> <h3>splitkvx</h3> <pre> (class=conversion #args=3) Splits string by separators into map without type inference (keys and values are strings). First argument is string to split; second argument is pair separator; third argument is field separator.
Example:
splitkvx(&quot;a=3,b=4,c=5&quot;, &quot;=&quot;, &quot;,&quot;) = {&quot;a&quot;:&quot;3&quot;,&quot;b&quot;:&quot;4&quot;,&quot;c&quot;:&quot;5&quot;}</pre> <h3>splitnv</h3> <pre> (class=conversion #args=2) Splits string by separator into integer-indexed map with type inference. First argument is string to split; second argument is separator to split on.
Example:
splitnv(&quot;a,b,c&quot;, &quot;,&quot;) = {&quot;1&quot;:&quot;a&quot;,&quot;2&quot;:&quot;b&quot;,&quot;3&quot;:&quot;c&quot;}</pre> <h3>splitnvx</h3> <pre> (class=conversion #args=2) Splits string by separator into integer-indexed map without type inference (values are strings). First argument is string to split; second argument is separator to split on.
Example:
splitnvx(&quot;3,4,5&quot;, &quot;,&quot;) = {&quot;1&quot;:&quot;3&quot;,&quot;2&quot;:&quot;4&quot;,&quot;3&quot;:&quot;5&quot;}</pre> <h3>sqrt</h3> <pre> (class=math #args=1) Square root.</pre> <h3>ssub</h3> <pre> (class=string #args=3) Like sub but does no regexing. No characters are special.
Example:
ssub(&quot;abc.def&quot;, &quot;.&quot;, &quot;X&quot;) gives &quot;abcXdef&quot;</pre> <h3>stat</h3> <pre> (class=system #args=1) Returns a map containing information about the provided path: &quot;name&quot; with string value, &quot;size&quot; as decimal int value, &quot;mode&quot; as octal int value, &quot;modtime&quot; as int-valued epoch seconds, and &quot;isdir&quot; as boolean value.
Examples:
stat(&quot;./mlr&quot;) gives {
  &quot;name&quot;: &quot;mlr&quot;,
  &quot;size&quot;: 38391584,
  &quot;mode&quot;: 0755,
  &quot;modtime&quot;: 1715207874,
  &quot;isdir&quot;: false
}
stat(&quot;./mlr&quot;)[&quot;size&quot;] gives 38391584</pre> <h3>stddev</h3> <pre> (class=stats #args=1) Returns the sample standard deviation of values in an array or map. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
stddev([4,5,9,10,11]) is 3.1144823</pre> <h3>strfntime</h3> <pre> (class=time #args=2) Formats integer nanoseconds since the epoch as timestamp. Format strings are as at https://pkg.go.dev/github.com/lestrrat-go/strftime, with the Miller-specific addition of &quot;%1S&quot; through &quot;%9S&quot; which format the seconds with 1 through 9 decimal places, respectively. (&quot;%S&quot; uses no decimal places.) See also https://miller.readthedocs.io/en/latest/reference-dsl-time/ for more information on the differences from the C library (&quot;man strftime&quot; on your system). See also strftime_local.
Examples:
strfntime(1440768801123456789,&quot;%Y-%m-%dT%H:%M:%SZ&quot;)  = &quot;2015-08-28T13:33:21Z&quot;
strfntime(1440768801123456789,&quot;%Y-%m-%dT%H:%M:%3SZ&quot;) = &quot;2015-08-28T13:33:21.123Z&quot;
strfntime(1440768801123456789,&quot;%Y-%m-%dT%H:%M:%6SZ&quot;) = &quot;2015-08-28T13:33:21.123456Z&quot;</pre> <h3>strfntime_local</h3> <pre> (class=time #args=2,3) Like strfntime but consults the $TZ environment variable to get local time zone.
Examples:
strfntime_local(1440768801123456789, &quot;%Y-%m-%d %H:%M:%S %z&quot;)  = &quot;2015-08-28 16:33:21 +0300&quot; with TZ=&quot;Asia/Istanbul&quot;
strfntime_local(1440768801123456789, &quot;%Y-%m-%d %H:%M:%3S %z&quot;) = &quot;2015-08-28 16:33:21.123 +0300&quot; with TZ=&quot;Asia/Istanbul&quot;
strfntime_local(1440768801123456789, &quot;%Y-%m-%d %H:%M:%3S %z&quot;, &quot;Asia/Istanbul&quot;) = &quot;2015-08-28 16:33:21.123 +0300&quot;
strfntime_local(1440768801123456789, &quot;%Y-%m-%d %H:%M:%9S %z&quot;, &quot;Asia/Istanbul&quot;) = &quot;2015-08-28 16:33:21.123456789 +0300&quot;</pre> <h3>strftime</h3> <pre> (class=time #args=2) Formats seconds since the epoch as timestamp. Format strings are as at https://pkg.go.dev/github.com/lestrrat-go/strftime, with the Miller-specific addition of &quot;%1S&quot; through &quot;%9S&quot; which format the seconds with 1 through 9 decimal places, respectively. (&quot;%S&quot; uses no decimal places.) See also https://miller.readthedocs.io/en/latest/reference-dsl-time/ for more information on the differences from the C library (&quot;man strftime&quot; on your system). See also strftime_local.
Examples:
strftime(1440768801.7,&quot;%Y-%m-%dT%H:%M:%SZ&quot;)  = &quot;2015-08-28T13:33:21Z&quot;
strftime(1440768801.7,&quot;%Y-%m-%dT%H:%M:%3SZ&quot;) = &quot;2015-08-28T13:33:21.700Z&quot;</pre> <h3>strftime_local</h3> <pre> (class=time #args=2,3) Like strftime but consults the $TZ environment variable to get local time zone.
Examples:
strftime_local(1440768801.7, &quot;%Y-%m-%d %H:%M:%S %z&quot;)  = &quot;2015-08-28 16:33:21 +0300&quot; with TZ=&quot;Asia/Istanbul&quot;
strftime_local(1440768801.7, &quot;%Y-%m-%d %H:%M:%3S %z&quot;) = &quot;2015-08-28 16:33:21.700 +0300&quot; with TZ=&quot;Asia/Istanbul&quot;
strftime_local(1440768801.7, &quot;%Y-%m-%d %H:%M:%3S %z&quot;, &quot;Asia/Istanbul&quot;) = &quot;2015-08-28 16:33:21.700 +0300&quot;</pre> <h3>string</h3> <pre> (class=conversion #args=1) Convert int/float/bool/string/array/map to string.</pre> <h3>strip</h3> <pre> (class=string #args=1) Strip leading and trailing whitespace from string.</pre> <h3>strlen</h3> <pre> (class=string #args=1) String length.</pre> <h3>strmatch</h3> <pre> (class=string #args=2) Boolean yes/no for whether the stringable first argument matches the regular-expression second argument. No regex captures are provided; please see `strmatch`.
Examples:
strmatch(&quot;a&quot;, &quot;abc&quot;) is false
strmatch(&quot;abc&quot;, &quot;a&quot;) is true
strmatch(&quot;abc&quot;, &quot;a[a-z]c&quot;) is true
strmatch(&quot;abc&quot;, &quot;(a).(c)&quot;) is true
strmatch(12345, &quot;34&quot;) is true</pre> <h3>strmatchx</h3> <pre> (class=string #args=2) Extended information for whether the stringable first argument matches the regular-expression second argument. Regex captures are provided in the return-value map; \1, \2, etc. are not set, in contrast to the `=~` operator. As well, while the `=~` operator limits matches to \1 through \9, an arbitrary number are supported here.
Examples:
strmatchx(&quot;a&quot;, &quot;abc&quot;) returns:
  {
    &quot;matched&quot;: false
  }
strmatchx(&quot;abc&quot;, &quot;a&quot;) returns:
  {
    &quot;matched&quot;: true,
    &quot;full_capture&quot;: &quot;a&quot;,
    &quot;full_start&quot;: 1,
    &quot;full_end&quot;: 1
  }
strmatchx(&quot;[zy:3458]&quot;, &quot;([a-z]+):([0-9]+)&quot;) returns:
  {
    &quot;matched&quot;: true,
    &quot;full_capture&quot;: &quot;zy:3458&quot;,
    &quot;full_start&quot;: 2,
    &quot;full_end&quot;: 8,
    &quot;captures&quot;: [&quot;zy&quot;, &quot;3458&quot;],
    &quot;starts&quot;: [2, 5],
    &quot;ends&quot;: [3, 8]
  }</pre> <h3>strpntime</h3> <pre> (class=time #args=2) strpntime: Parses timestamp as integer nanoseconds since the epoch. See also strpntime_local.
Examples:
strpntime(&quot;2015-08-28T13:33:21Z&quot;,      &quot;%Y-%m-%dT%H:%M:%SZ&quot;)   = 1440768801000000000
strpntime(&quot;2015-08-28T13:33:21.345Z&quot;,  &quot;%Y-%m-%dT%H:%M:%SZ&quot;)   = 1440768801345000000
strpntime(&quot;1970-01-01 00:00:00 -0400&quot;, &quot;%Y-%m-%d %H:%M:%S %z&quot;) = 14400000000000
strpntime(&quot;1970-01-01 00:00:00 +0200&quot;, &quot;%Y-%m-%d %H:%M:%S %z&quot;) = -7200000000000</pre> <h3>strpntime_local</h3> <pre> (class=time #args=2,3) Like strpntime but consults the $TZ environment variable to get local time zone.
Examples:
strpntime_local(&quot;2015-08-28T13:33:21Z&quot;,    &quot;%Y-%m-%dT%H:%M:%SZ&quot;) = 1440758001000000000 with TZ=&quot;Asia/Istanbul&quot;
strpntime_local(&quot;2015-08-28T13:33:21.345Z&quot;,&quot;%Y-%m-%dT%H:%M:%SZ&quot;) = 1440758001345000000 with TZ=&quot;Asia/Istanbul&quot;
strpntime_local(&quot;2015-08-28 13:33:21&quot;,     &quot;%Y-%m-%d %H:%M:%S&quot;)  = 1440758001000000000 with TZ=&quot;Asia/Istanbul&quot;
strpntime_local(&quot;2015-08-28 13:33:21&quot;,     &quot;%Y-%m-%d %H:%M:%S&quot;, &quot;Asia/Istanbul&quot;) = 1440758001000000000</pre> <h3>strptime</h3> <pre> (class=time #args=2) strptime: Parses timestamp as floating-point seconds since the epoch. See also strptime_local.
Examples:
strptime(&quot;2015-08-28T13:33:21Z&quot;,      &quot;%Y-%m-%dT%H:%M:%SZ&quot;)   = 1440768801.000000
strptime(&quot;2015-08-28T13:33:21.345Z&quot;,  &quot;%Y-%m-%dT%H:%M:%SZ&quot;)   = 1440768801.345000
strptime(&quot;1970-01-01 00:00:00 -0400&quot;, &quot;%Y-%m-%d %H:%M:%S %z&quot;) = 14400
strptime(&quot;1970-01-01 00:00:00 +0200&quot;, &quot;%Y-%m-%d %H:%M:%S %z&quot;) = -7200</pre> <h3>strptime_local</h3> <pre> (class=time #args=2,3) Like strptime but consults the $TZ environment variable to get local time zone.
Examples:
strptime_local(&quot;2015-08-28T13:33:21Z&quot;,    &quot;%Y-%m-%dT%H:%M:%SZ&quot;) = 1440758001     with TZ=&quot;Asia/Istanbul&quot;
strptime_local(&quot;2015-08-28T13:33:21.345Z&quot;,&quot;%Y-%m-%dT%H:%M:%SZ&quot;) = 1440758001.345 with TZ=&quot;Asia/Istanbul&quot;
strptime_local(&quot;2015-08-28 13:33:21&quot;,     &quot;%Y-%m-%d %H:%M:%S&quot;)  = 1440758001     with TZ=&quot;Asia/Istanbul&quot;
strptime_local(&quot;2015-08-28 13:33:21&quot;,     &quot;%Y-%m-%d %H:%M:%S&quot;, &quot;Asia/Istanbul&quot;) = 1440758001</pre> <h3>sub</h3> <pre> (class=string #args=3) '$name = sub($name, &quot;old&quot;, &quot;new&quot;)': replace once (first match, if there are multiple matches), with support for regular expressions. Capture groups \1 through \9 in the new part are matched from (...) in the old part, and must be used within the same call to sub -- they don't persist for subsequent DSL statements. See also =~ and regextract. See also &quot;Regular expressions&quot; at https://miller.readthedocs.io.
Examples:
sub(&quot;ababab&quot;, &quot;ab&quot;, &quot;XY&quot;) gives &quot;XYabab&quot;
sub(&quot;abc.def&quot;, &quot;.&quot;, &quot;X&quot;) gives &quot;Xbc.def&quot;
sub(&quot;abc.def&quot;, &quot;\.&quot;, &quot;X&quot;) gives &quot;abcXdef&quot;
sub(&quot;abcdefg&quot;, &quot;[ce]&quot;, &quot;X&quot;) gives &quot;abXdefg&quot;
sub(&quot;prefix4529:suffix8567&quot;, &quot;suffix([0-9]+)&quot;, &quot;name\1&quot;) gives &quot;prefix4529:name8567&quot;</pre> <h3>substr</h3> <pre> (class=string #args=3) substr is an alias for substr0. See also substr1. Miller is generally 1-up with all array and string indices, but, this is a backward-compatibility issue with Miller 5 and below. Arrays are new in Miller 6; the substr function is older.</pre> <h3>substr0</h3> <pre> (class=string #args=3) substr0(s,m,n) gives substring of s from 0-up position m to n inclusive. Negative indices -len .. -1 alias to 0 .. len-1. See also substr and substr1.</pre> <h3>substr1</h3> <pre> (class=string #args=3) substr1(s,m,n) gives substring of s from 1-up position m to n inclusive. Negative indices -len .. -1 alias to 1 .. len. See also substr and substr0.</pre> <h3>sum</h3> <pre> (class=stats #args=1) Returns the sum of values in an array or map. Returns error for non-array/non-map types.
Example:
sum([1,2,3,4,5]) is 15</pre> <h3>sum2</h3> <pre> (class=stats #args=1) Returns the sum of squares of values in an array or map. Returns error for non-array/non-map types.
Example:
sum2([1,2,3,4,5]) is 55</pre> <h3>sum3</h3> <pre> (class=stats #args=1) Returns the sum of cubes of values in an array or map. Returns error for non-array/non-map types.
Example:
sum3([1,2,3,4,5]) is 225</pre> <h3>sum4</h3> <pre> (class=stats #args=1) Returns the sum of fourth powers of values in an array or map. Returns error for non-array/non-map types.
Example:
sum4([1,2,3,4,5]) is 979</pre> <h3>sysntime</h3> <pre> (class=time #args=0) Returns the system time in 64-bit nanoseconds since the epoch.</pre> <h3>system</h3> <pre> (class=system #args=1) Run command string, yielding its stdout minus final carriage return.</pre> <h3>systime</h3> <pre> (class=time #args=0) Returns the system time in floating-point seconds since the epoch.</pre> <h3>systimeint</h3> <pre> (class=time #args=0) Returns the system time in integer seconds since the epoch.</pre> <h3>tan</h3> <pre> (class=math #args=1) Trigonometric tangent.</pre> <h3>tanh</h3> <pre> (class=math #args=1) Hyperbolic tangent.</pre> <h3>tolower</h3> <pre> (class=string #args=1) Convert string to lowercase.</pre> <h3>toupper</h3> <pre> (class=string #args=1) Convert string to uppercase.</pre> <h3>truncate</h3> <pre> (class=string #args=2) Truncates string first argument to max length of int second argument.</pre> <h3>typeof</h3> <pre> (class=typing #args=1) Convert argument to type of argument (e.g. &quot;str&quot;). For debug.</pre> <h3>unflatten</h3> <pre> (class=collections #args=2) Reverses flatten. Useful for nested JSON-like structures for non-JSON file formats like CSV. The first argument is a map, and the second argument is the flatten separator. See also arrayify. See &quot;Flatten/unflatten: converting between JSON and tabular formats&quot; at https://miller.readthedocs.io for more information.
Example:
unflatten({&quot;a.b.c&quot; : 4}, &quot;.&quot;) is {&quot;a&quot;: &quot;b&quot;: { &quot;c&quot;: 4 }}.</pre> <h3>unformat</h3> <pre> (class=string #args=2) Using first argument as format string, unpacks second argument into an array of matches, with type-inference. On non-match, returns error -- use is_error() to check.
Examples:
unformat(&quot;{}:{}:{}&quot;,  &quot;1:2:3&quot;) gives [1, 2, 3].
unformat(&quot;{}h{}m{}s&quot;, &quot;3h47m22s&quot;) gives [3, 47, 22].
is_error(unformat(&quot;{}h{}m{}s&quot;, &quot;3:47:22&quot;)) gives true.</pre> <h3>unformatx</h3> <pre> (class=string #args=2) Same as unformat, but without type-inference.
Examples:
unformatx(&quot;{}:{}:{}&quot;,  &quot;1:2:3&quot;) gives [&quot;1&quot;, &quot;2&quot;, &quot;3&quot;].
unformatx(&quot;{}h{}m{}s&quot;, &quot;3h47m22s&quot;) gives [&quot;3&quot;, &quot;47&quot;, &quot;22&quot;].
is_error(unformatx(&quot;{}h{}m{}s&quot;, &quot;3:47:22&quot;)) gives true.</pre> <h3>upntime</h3> <pre> (class=time #args=0) Returns the time in 64-bit nanoseconds since the current Miller program was started.</pre> <h3>uptime</h3> <pre> (class=time #args=0) Returns the time in floating-point seconds since the current Miller program was started.</pre> <h3>urand</h3> <pre> (class=math #args=0) Floating-point numbers uniformly distributed on the unit interval.
Example:
Int-valued example: '$n=floor(20+urand()*11)'.</pre> <h3>urand32</h3> <pre> (class=math #args=0) Integer uniformly distributed 0 and 2**32-1 inclusive.</pre> <h3>urandelement</h3> <pre> (class=math #args=1) Random sample from the first argument, which must be an non-empty array.</pre> <h3>urandint</h3> <pre> (class=math #args=2) Integer uniformly distributed between inclusive integer endpoints.</pre> <h3>urandrange</h3> <pre> (class=math #args=2) Floating-point numbers uniformly distributed on the interval [a, b).</pre> <h3>utf8_to_latin1</h3> <pre> (class=string #args=1) Tries to convert UTF-8-encoded string to Latin-1-encoded string. If argument is array or map, recurses into it.
Examples:
$y = utf8_to_latin1($x)
$* = utf8_to_latin1($*)</pre> <h3>variance</h3> <pre> (class=stats #args=1) Returns the sample variance of values in an array or map. Returns empty string AKA void for array/map of length less than two; returns error for non-array/non-map types.
Example:
variance([4,5,9,10,11]) is 9.7</pre> <h3>version</h3> <pre> (class=system #args=0) Returns the Miller version as a string.</pre> <h3>!</h3> <pre> (class=boolean #args=1) Logical negation.</pre> <h3>!=</h3> <pre> (class=boolean #args=2) String/numeric inequality. Mixing number and string results in string compare.</pre> <h3>!=~</h3> <pre> (class=boolean #args=2) String (left-hand side) does not match regex (right-hand side), e.g. '$name !=~ &quot;^a.*b$&quot;'.</pre> <h3>%</h3> <pre> (class=arithmetic #args=2) Remainder; never negative-valued (pythonic).</pre> <h3>&amp;</h3> <pre> (class=arithmetic #args=2) Bitwise AND.</pre> <h3>&amp;&amp;</h3> <pre> (class=boolean #args=2) Logical AND.</pre> <h3>*</h3> <pre> (class=arithmetic #args=2) Multiplication, with integer*integer overflow to float.</pre> <h3>**</h3> <pre> (class=arithmetic #args=2) Exponentiation. Same as pow, but as an infix operator.</pre> <h3>+</h3> <pre> (class=arithmetic #args=1,2) Addition as binary operator; unary plus operator.</pre> <h3>-</h3> <pre> (class=arithmetic #args=1,2) Subtraction as binary operator; unary negation operator.</pre> <h3>.</h3> <pre> (class=string #args=2) String concatenation. Non-strings are coerced, so you can do '&quot;ax&quot;.98' etc.</pre> <h3>.*</h3> <pre> (class=arithmetic #args=2) Multiplication, with integer-to-integer overflow.</pre> <h3>.+</h3> <pre> (class=arithmetic #args=2) Addition, with integer-to-integer overflow.</pre> <h3>.-</h3> <pre> (class=arithmetic #args=2) Subtraction, with integer-to-integer overflow.</pre> <h3>./</h3> <pre> (class=arithmetic #args=2) Integer division, rounding toward zero.</pre> <h3>/</h3> <pre> (class=arithmetic #args=2) Division. Integer / integer is integer when exact, else floating-point: e.g. 6/3 is 2 but 6/4 is 1.5.</pre> <h3>//</h3> <pre> (class=arithmetic #args=2) Pythonic integer division, rounding toward negative.</pre> <h3>&lt;</h3> <pre> (class=boolean #args=2) String/numeric less-than. Mixing number and string results in string compare.</pre> <h3>&lt;&lt;</h3> <pre> (class=arithmetic #args=2) Bitwise left-shift.</pre> <h3>&lt;=</h3> <pre> (class=boolean #args=2) String/numeric less-than-or-equals. Mixing number and string results in string compare.</pre> <h3>&lt;=&gt;</h3> <pre> (class=boolean #args=2) Comparator, nominally for sorting. Given a &lt;=&gt; b, returns &lt;0, 0, &gt;0 as a &lt; b, a == b, or a &gt; b, respectively.</pre> <h3>==</h3> <pre> (class=boolean #args=2) String/numeric equality. Mixing number and string results in string compare.</pre> <h3>=~</h3> <pre> (class=boolean #args=2) String (left-hand side) matches regex (right-hand side), e.g. '$name =~ &quot;^a.*b$&quot;'. Capture groups \1 through \9 are matched from (...) in the right-hand side, and can be used within subsequent DSL statements. See also &quot;Regular expressions&quot; at https://miller.readthedocs.io.
Examples:
With if-statement: if ($url =~ &quot;http.*com&quot;) { ... }
Without if-statement: given $line = &quot;index ab09 file&quot;, and $line =~ &quot;([a-z][a-z])([0-9][0-9])&quot;, then $label = &quot;[\1:\2]&quot;, $label is &quot;[ab:09]&quot;</pre> <h3>&gt;</h3> <pre> (class=boolean #args=2) String/numeric greater-than. Mixing number and string results in string compare.</pre> <h3>&gt;=</h3> <pre> (class=boolean #args=2) String/numeric greater-than-or-equals. Mixing number and string results in string compare.</pre> <h3>&gt;&gt;</h3> <pre> (class=arithmetic #args=2) Bitwise signed right-shift.</pre> <h3>&gt;&gt;&gt;</h3> <pre> (class=arithmetic #args=2) Bitwise unsigned right-shift.</pre> <h3>?:</h3> <pre> (class=boolean #args=3) Standard ternary operator.</pre> <h3>??</h3> <pre> (class=boolean #args=2) Absent-coalesce operator. $a ?? 1 evaluates to 1 if $a isn't defined in the current record.</pre> <h3>???</h3> <pre> (class=boolean #args=2) Absent/empty-coalesce operator. $a ??? 1 evaluates to 1 if $a isn't defined in the current record, or has empty value.</pre> <h3>^</h3> <pre> (class=arithmetic #args=2) Bitwise XOR.</pre> <h3>^^</h3> <pre> (class=boolean #args=2) Logical XOR.</pre> <h3>|</h3> <pre> (class=arithmetic #args=2) Bitwise OR.</pre> <h3>||</h3> <pre> (class=boolean #args=2) Logical OR.</pre> <h3>~</h3> <pre> (class=arithmetic #args=1) Bitwise NOT. Beware '$y=~$x' since =~ is the regex-match operator: try '$y = ~$x'.</pre> <h2>KEYWORDS FOR PUT AND FILTER</h2>
 <h3>all</h3> <pre>all: used in &quot;emit1&quot;, &quot;emit&quot;, &quot;emitp&quot;, and &quot;unset&quot; as a synonym for @*</pre> <h3>begin</h3> <pre>begin: defines a block of statements to be executed before input records
are ingested. The body statements must be wrapped in curly braces.
  Example: 'begin { @count = 0 }'</pre> <h3>bool</h3> <pre>bool: declares a boolean local variable in the current curly-braced scope.
Type-checking happens at assignment: 'bool b = 1' is an error.</pre> <h3>break</h3> <pre>break: causes execution to continue after the body of the current for/while/do-while loop.</pre> <h3>call</h3> <pre>call: used for invoking a user-defined subroutine.
  Example: 'subr s(k,v) { print k . &quot; is &quot; . v} call s(&quot;a&quot;, $a)'</pre> <h3>continue</h3> <pre>continue: causes execution to skip the remaining statements in the body of
the current for/while/do-while loop. For-loop increments are still applied.</pre> <h3>do</h3> <pre>do: with &quot;while&quot;, introduces a do-while loop. The body statements must be wrapped
in curly braces.</pre> <h3>dump</h3> <pre>dump: prints all currently defined out-of-stream variables immediately
to stdout as JSON.
With &gt;, &gt;&gt;, or |, the data do not go directly to stdout but are instead
redirected.
The &gt; and &gt;&gt; are for write and append, as in the shell, but (as with awk) the
file-overwrite for &gt; is on first write, not per record. The | is for piping to
a process which will process the data. There will be one open file for each
distinct file name (for &gt; and &gt;&gt;) or one subordinate process for each distinct
value of the piped-to command (for |). Output-formatting flags are taken from
the main command line.
  Example: mlr --from f.dat put -q '@v[NR]=$*; end { dump }'
  Example: mlr --from f.dat put -q '@v[NR]=$*; end { dump &gt;  &quot;mytap.dat&quot;}'
  Example: mlr --from f.dat put -q '@v[NR]=$*; end { dump &gt;&gt; &quot;mytap.dat&quot;}'
  Example: mlr --from f.dat put -q '@v[NR]=$*; end { dump | &quot;jq .[]&quot;}'</pre> <h3>edump</h3> <pre>edump: prints all currently defined out-of-stream variables immediately
to stderr as JSON.
  Example: mlr --from f.dat put -q '@v[NR]=$*; end { edump }'</pre> <h3>elif</h3> <pre>elif: the way Miller spells &quot;else if&quot;. The body statements must be wrapped
in curly braces.</pre> <h3>else</h3> <pre>else: terminates an if/elif/elif chain. The body statements must be wrapped
in curly braces.</pre> <h3>emit1</h3> <pre>emit1: inserts an out-of-stream variable into the output record stream. Unlike
the other map variants, side-by-sides, indexing, and redirection are not supported,
but you can emit any map-valued expression.
  Example: mlr --from f.dat put 'emit1 $*'
  Example: mlr --from f.dat put 'emit1 mapsum({&quot;id&quot;: NR}, $*)'
Please see https://miller.readthedocs.io://johnkerl.org/miller/doc for more information.</pre> <h3>emit</h3> <pre>emit: inserts an out-of-stream variable into the output record stream. Hashmap
indices present in the data but not slotted by emit arguments are not output.
With &gt;, &gt;&gt;, or |, the data do not become part of the output record stream but
are instead redirected.
The &gt; and &gt;&gt; are for write and append, as in the shell, but (as with awk) the
file-overwrite for &gt; is on first write, not per record. The | is for piping to
a process which will process the data. There will be one open file for each
distinct file name (for &gt; and &gt;&gt;) or one subordinate process for each distinct
value of the piped-to command (for |). Output-formatting flags are taken from
the main command line.
You can use any of the output-format command-line flags, e.g. --ocsv, --ofs,
etc., to control the format of the output if the output is redirected. See also mlr -h.
  Example: mlr --from f.dat put 'emit &gt;  &quot;/tmp/data-&quot;.$a, $*'
  Example: mlr --from f.dat put 'emit &gt;  &quot;/tmp/data-&quot;.$a, mapexcept($*, &quot;a&quot;)'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit @sums'
  Example: mlr --from f.dat put --ojson '@sums[$a][$b]+=$x; emit &gt; &quot;tap-&quot;.$a.$b.&quot;.dat&quot;, @sums'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit @sums, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit &gt;  &quot;mytap.dat&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit &gt;&gt; &quot;mytap.dat&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit | &quot;gzip &gt; mytap.dat.gz&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit &gt; stderr, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emit | &quot;grep somepattern&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
Please see https://miller.readthedocs.io://johnkerl.org/miller/doc for more information.</pre> <h3>emitf</h3> <pre>emitf: inserts non-indexed out-of-stream variable(s) side-by-side into the
output record stream.
With &gt;, &gt;&gt;, or |, the data do not become part of the output record stream but
are instead redirected.
The &gt; and &gt;&gt; are for write and append, as in the shell, but (as with awk) the
file-overwrite for &gt; is on first write, not per record. The | is for piping to
a process which will process the data. There will be one open file for each
distinct file name (for &gt; and &gt;&gt;) or one subordinate process for each distinct
value of the piped-to command (for |). Output-formatting flags are taken from
the main command line.
You can use any of the output-format command-line flags, e.g. --ocsv, --ofs,
etc., to control the format of the output if the output is redirected. See also mlr -h.
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf @a'
  Example: mlr --from f.dat put --oxtab '@a=$i;@b+=$x;@c+=$y; emitf &gt; &quot;tap-&quot;.$i.&quot;.dat&quot;, @a'
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf @a, @b, @c'
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf &gt; &quot;mytap.dat&quot;, @a, @b, @c'
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf &gt;&gt; &quot;mytap.dat&quot;, @a, @b, @c'
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf &gt; stderr, @a, @b, @c'
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf | &quot;grep somepattern&quot;, @a, @b, @c'
  Example: mlr --from f.dat put '@a=$i;@b+=$x;@c+=$y; emitf | &quot;grep somepattern &gt; mytap.dat&quot;, @a, @b, @c'
Please see https://miller.readthedocs.io://johnkerl.org/miller/doc for more information.</pre> <h3>emitp</h3> <pre>emitp: inserts an out-of-stream variable into the output record stream.
Hashmap indices present in the data but not slotted by emitp arguments are
output concatenated with &quot;:&quot;.
With &gt;, &gt;&gt;, or |, the data do not become part of the output record stream but
are instead redirected.
The &gt; and &gt;&gt; are for write and append, as in the shell, but (as with awk) the
file-overwrite for &gt; is on first write, not per record. The | is for piping to
a process which will process the data. There will be one open file for each
distinct file name (for &gt; and &gt;&gt;) or one subordinate process for each distinct
value of the piped-to command (for |). Output-formatting flags are taken from
the main command line.
You can use any of the output-format command-line flags, e.g. --ocsv, --ofs,
etc., to control the format of the output if the output is redirected. See also mlr -h.
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp @sums'
  Example: mlr --from f.dat put --opprint '@sums[$a][$b]+=$x; emitp &gt; &quot;tap-&quot;.$a.$b.&quot;.dat&quot;, @sums'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp @sums, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp &gt;  &quot;mytap.dat&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp &gt;&gt; &quot;mytap.dat&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp | &quot;gzip &gt; mytap.dat.gz&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp &gt; stderr, @*, &quot;index1&quot;, &quot;index2&quot;'
  Example: mlr --from f.dat put '@sums[$a][$b]+=$x; emitp | &quot;grep somepattern&quot;, @*, &quot;index1&quot;, &quot;index2&quot;'
Please see https://miller.readthedocs.io://johnkerl.org/miller/doc for more information.</pre> <h3>end</h3> <pre>end: defines a block of statements to be executed after input records
are ingested. The body statements must be wrapped in curly braces.
  Example: 'end { emit @count }'
  Example: 'end { eprint &quot;Final count is &quot; . @count }'</pre> <h3>eprint</h3> <pre>eprint: prints expression immediately to stderr.
  Example: mlr --from f.dat put -q 'eprint &quot;The sum of x and y is &quot;.($x+$y)'
  Example: mlr --from f.dat put -q 'for (k, v in $*) { eprint k . &quot; =&gt; &quot; . v }'
  Example: mlr --from f.dat put  '(NR % 1000 == 0) { eprint &quot;Checkpoint &quot;.NR}'</pre> <h3>eprintn</h3> <pre>eprintn: prints expression immediately to stderr, without trailing newline.
  Example: mlr --from f.dat put -q 'eprintn &quot;The sum of x and y is &quot;.($x+$y); eprint &quot;&quot;'</pre> <h3>false</h3> <pre>false: the boolean literal value.</pre> <h3>filter</h3> <pre>filter: includes/excludes the record in the output record stream.
  Example: mlr --from f.dat put 'filter (NR == 2 || $x &gt; 5.4)'
Instead of put with 'filter false' you can simply use put -q.  The following
uses the input record to accumulate data but only prints the running sum
without printing the input record:
  Example: mlr --from f.dat put -q '@running_sum += $x * $y; emit @running_sum'</pre> <h3>float</h3> <pre>float: declares a floating-point local variable in the current curly-braced scope.
Type-checking happens at assignment: 'float x = 0' is an error.</pre> <h3>for</h3> <pre>for: defines a for-loop using one of three styles. The body statements must
be wrapped in curly braces.
For-loop over stream record:
  Example:  'for (k, v in $*) { ... }'
For-loop over out-of-stream variables:
  Example: 'for (k, v in @counts) { ... }'
  Example: 'for ((k1, k2), v in @counts) { ... }'
  Example: 'for ((k1, k2, k3), v in @*) { ... }'
C-style for-loop:
  Example:  'for (var i = 0, var b = 1; i &lt; 10; i += 1, b *= 2) { ... }'</pre> <h3>func</h3> <pre>func: used for defining a user-defined function.
  Example: 'func f(a,b) { return sqrt(a**2+b**2)} $d = f($x, $y)'</pre> <h3>funct</h3> <pre>funct: used for saying that a function argument is a user-defined function.
  Example: 'func g(num a, num b, funct f) :num { return f(a**2+b**2) }'</pre> <h3>if</h3> <pre>if: starts an if/elif/elif chain. The body statements must be wrapped
in curly braces.</pre> <h3>in</h3> <pre>in: used in for-loops over stream records or out-of-stream variables.</pre> <h3>int</h3> <pre>int: declares an integer local variable in the current curly-braced scope.
Type-checking happens at assignment: 'int x = 0.0' is an error.</pre> <h3>map</h3> <pre>map: declares a map-valued local variable in the current curly-braced scope.
Type-checking happens at assignment: 'map b = 0' is an error. map b = {} is
always OK. map b = a is OK or not depending on whether a is a map.</pre> <h3>num</h3> <pre>num: declares an int/float local variable in the current curly-braced scope.
Type-checking happens at assignment: 'num b = true' is an error.</pre> <h3>print</h3> <pre>print: prints expression immediately to stdout.
  Example: mlr --from f.dat put -q 'print &quot;The sum of x and y is &quot;.($x+$y)'
  Example: mlr --from f.dat put -q 'for (k, v in $*) { print k . &quot; =&gt; &quot; . v }'
  Example: mlr --from f.dat put  '(NR % 1000 == 0) { print &gt; stderr, &quot;Checkpoint &quot;.NR}'</pre> <h3>printn</h3> <pre>printn: prints expression immediately to stdout, without trailing newline.
  Example: mlr --from f.dat put -q 'printn &quot;.&quot;; end { print &quot;&quot; }'</pre> <h3>return</h3> <pre>return: specifies the return value from a user-defined function.
Omitted return statements (including via if-branches) result in an absent-null
return value, which in turns results in a skipped assignment to an LHS.</pre> <h3>stderr</h3> <pre>stderr: Used for tee, emit, emitf, emitp, print, and dump in place of filename
to print to standard error.</pre> <h3>stdout</h3> <pre>stdout: Used for tee, emit, emitf, emitp, print, and dump in place of filename
to print to standard output.</pre> <h3>str</h3> <pre>str: declares a string local variable in the current curly-braced scope.
Type-checking happens at assignment.</pre> <h3>subr</h3> <pre>subr: used for defining a subroutine.
  Example: 'subr s(k,v) { print k . &quot; is &quot; . v} call s(&quot;a&quot;, $a)'</pre> <h3>tee</h3> <pre>tee: prints the current record to specified file.
This is an immediate print to the specified file (except for pprint format
which of course waits until the end of the input stream to format all output).
The &gt; and &gt;&gt; are for write and append, as in the shell, but (as with awk) the
file-overwrite for &gt; is on first write, not per record. The | is for piping to
a process which will process the data. There will be one open file for each
distinct file name (for &gt; and &gt;&gt;) or one subordinate process for each distinct
value of the piped-to command (for |). Output-formatting flags are taken from
the main command line.
You can use any of the output-format command-line flags, e.g. --ocsv, --ofs,
etc., to control the format of the output. See also mlr -h.
emit with redirect and tee with redirect are identical, except tee can only
output $*.
  Example: mlr --from f.dat put 'tee &gt;  &quot;/tmp/data-&quot;.$a, $*'
  Example: mlr --from f.dat put 'tee &gt;&gt; &quot;/tmp/data-&quot;.$a.$b, $*'
  Example: mlr --from f.dat put 'tee &gt;  stderr, $*'
  Example: mlr --from f.dat put -q 'tee | &quot;tr \[a-z\\] \[A-Z\\]&quot;, $*'
  Example: mlr --from f.dat put -q 'tee | &quot;tr \[a-z\\] \[A-Z\\] &gt; /tmp/data-&quot;.$a, $*'
  Example: mlr --from f.dat put -q 'tee | &quot;gzip &gt; /tmp/data-&quot;.$a.&quot;.gz&quot;, $*'
  Example: mlr --from f.dat put -q --ojson 'tee | &quot;gzip &gt; /tmp/data-&quot;.$a.&quot;.gz&quot;, $*'</pre> <h3>true</h3> <pre>true: the boolean literal value.</pre> <h3>unset</h3> <pre>unset: clears field(s) from the current record, or an out-of-stream or local variable.
  Example: mlr --from f.dat put 'unset $x'
  Example: mlr --from f.dat put 'unset $*'
  Example: mlr --from f.dat put 'for (k, v in $*) { if (k =~ &quot;a.*&quot;) { unset $[k] } }'
  Example: mlr --from f.dat put '...; unset @sums'
  Example: mlr --from f.dat put '...; unset @sums[&quot;green&quot;]'
  Example: mlr --from f.dat put '...; unset @*'</pre> <h3>var</h3> <pre>var: declares an untyped local variable in the current curly-braced scope.
  Examples: 'var a=1', 'var xyz=&quot;&quot;'</pre> <h3>while</h3> <pre>while: introduces a while loop, or with &quot;do&quot;, introduces a do-while loop.
The body statements must be wrapped in curly braces.</pre> <h3>ENV</h3> <pre>ENV: access to environment variables by name, e.g. '$home = ENV[&quot;HOME&quot;]'</pre> <h3>FILENAME</h3> <pre>FILENAME: evaluates to the name of the current file being processed.</pre> <h3>FILENUM</h3> <pre>FILENUM: evaluates to the number of the current file being processed,
starting with 1.</pre> <h3>FNR</h3> <pre>FNR: evaluates to the number of the current record within the current file
being processed, starting with 1. Resets at the start of each file.</pre> <h3>IFS</h3> <pre>IFS: evaluates to the input field separator from the command line.</pre> <h3>IPS</h3> <pre>IPS: evaluates to the input pair separator from the command line.</pre> <h3>IRS</h3> <pre>IRS: evaluates to the input record separator from the command line,
or to LF or CRLF from the input data if in autodetect mode (which is
the default).</pre> <h3>M_E</h3> <pre>M_E: the mathematical constant e.</pre> <h3>M_PI</h3> <pre>M_PI: the mathematical constant pi.</pre> <h3>NF</h3> <pre>NF: evaluates to the number of fields in the current record.</pre> <h3>NR</h3> <pre>NR: evaluates to the number of the current record over all files
being processed, starting with 1. Does not reset at the start of each file.</pre> <h3>OFS</h3> <pre>OFS: evaluates to the output field separator from the command line.</pre> <h3>OPS</h3> <pre>OPS: evaluates to the output pair separator from the command line.</pre> <h3>ORS</h3> <pre>ORS: evaluates to the output record separator from the command line,
or to LF or CRLF from the input data if in autodetect mode (which is
the default).</pre> <h2>AUTHOR</h2>
<p>Miller is written by John Kerl &lt;kerl.john.r@gmail.com&gt;.</p>
<p>This manual page has been composed from Miller's help output by Eric MSP Veith &lt;eveith@veith-m.de&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-awk/">awk</a>(1), <a href="/docs/linux/man/1-sed/">sed</a>(1), <a href="/docs/linux/man/1-cut/">cut</a>(1), <a href="/docs/linux/man/1-join/">join</a>(1), <a href="/docs/linux/man/1-sort/">sort</a>(1), RFC 4180: Common Format and MIME Type for Comma-Separated Values (CSV) Files, the Miller docsite https://miller.readthedocs.io</p>
