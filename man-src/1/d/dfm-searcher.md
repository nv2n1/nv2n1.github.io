---
title: "dfm-searcher(1)"
name: "dfm-searcher"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dfm-searcher/"
description: "dfm-searcher – file search tool for DDE"
---

<p>dfm-searcher – file search tool for DDE</p> <h2>SYNOPSIS</h2>
<pre><code>dfm-searcher [options] &lt;keyword&gt; [search_path]</code></pre><h2>DESCRIPTION</h2> <h3>Semantic Search:</h3>
<dl> 
<dt><b>--semantic</b>, <b>-s</b></dt> 
<dd>Enable semantic natural language search Example: dfm-searcher <b>-s</b> &quot;recent 3 days images&quot; <i>/home/user</i></dd>
</dl> <h3>Search Types:</h3>
<dl> 
<dt><b>--type=</b>&lt;filename|content|ocr&gt;</dt> 
<dd>Search type (default: filename) filename: Search by file name content: Search by file content ocr: Search by OCR text in images</dd>
</dl> <h3>Search Options:</h3>
<dl> 
<dt><b>--method=</b>&lt;indexed|realtime&gt;</dt> 
<dd>Search method (default: indexed)</dd> 
<dt><b>--query=</b>&lt;simple|boolean|wildcard&gt; Query type (default: simple)</dt> 
<dd>boolean: Separate keywords with | for OR, &amp; or , for AND</dd> 
<dt><b>--wildcard</b></dt> 
<dd>Enable wildcard search with * and ? patterns</dd> 
<dt><b>--case-sensitive</b></dt> 
<dd>Enable case sensitivity</dd> 
<dt><b>--include-hidden</b></dt> 
<dd>Include hidden files</dd> 
<dt><b>--pinyin</b></dt> 
<dd>Enable pinyin search (for filename search)</dd> 
<dt><b>--pinyin-acronym</b></dt> 
<dd>Enable pinyin acronym search (for filename search)</dd> 
<dt><b>--file-types=</b>&lt;types&gt;</dt> 
<dd>Filter by file types, comma separated</dd> 
<dt><b>--file-extensions=</b>&lt;exts&gt;</dt> 
<dd>Filter by file extensions, comma separated</dd> 
<dt><b>--exclude=</b>&lt;paths&gt;</dt> 
<dd>Exclude directories from search, comma separated</dd> 
<dt><b>--max-results=</b>&lt;number&gt;</dt> 
<dd>Maximum number of results (0 for unlimited)</dd> 
<dt><b>--max-preview=</b>&lt;length&gt;</dt> 
<dd>Max content preview length (for content/ocr search)</dd> 
<dt><b>--offset=</b>&lt;n&gt;</dt> 
<dd>Content offset: start reading from the n-th character (preview only, default 0)</dd> 
<dt><b>--filename=</b>&lt;keyword&gt;</dt> 
<dd>Search by filename in content/ocr index</dd>
</dl> <h3>Time Range Filter Options:</h3>
<dl> 
<dt><b>--time-field=</b>&lt;birth|modify&gt;</dt> 
<dd>Time field to filter (birth=creation, modify=modification)</dd> 
<dt><b>--time-last=</b>&lt;N&gt;&lt;unit&gt;</dt> 
<dd>Rolling time window: N units ago to now Units: m=minutes, h=hours, d=days, w=weeks, M=months, y=years Examples: <b>--time-last</b>=<i>3d</i> (last 3 days), <b>--time-last</b>=<i>2h</i> (last 2 hours)</dd> 
<dt><b>--time-today</b></dt> 
<dd>Filter files from today</dd> 
<dt><b>--time-yesterday</b></dt> 
<dd>Filter files from yesterday</dd> 
<dt><b>--time-this-week</b></dt> 
<dd>Filter files from this week</dd> 
<dt><b>--time-last-week</b></dt> 
<dd>Filter files from last week</dd> 
<dt><b>--time-this-month</b></dt> 
<dd>Filter files from this month</dd> 
<dt><b>--time-last-month</b></dt> 
<dd>Filter files from last month</dd> 
<dt><b>--time-this-year</b></dt> 
<dd>Filter files from this year</dd> 
<dt><b>--time-last-year</b></dt> 
<dd>Filter files from last year</dd> 
<dt><b>--time-range=</b>&lt;start&gt;,&lt;end&gt;</dt> 
<dd>Custom time range (format: YYYY-MM-DD or &quot;YYYY-MM-DD HH:MM&quot;) Example: <b>--time-range=</b>&quot;2025-01-01,2025-12-31&quot;</dd>
</dl> <h3>File Size Range Filter Options:</h3>
<dl> 
<dt><b>--size-min=</b>&lt;size&gt;</dt> 
<dd>Minimum file size (e.g., 1K, 10M, 1G, 512) Units: K=KB, M=MB, G=GB, T=TB (default: bytes)</dd> 
<dt><b>--size-max=</b>&lt;size&gt;</dt> 
<dd>Maximum file size (e.g., 1K, 10M, 1G, 512) Units: K=KB, M=MB, G=GB, T=TB (default: bytes) Example: <b>--size-min</b>=<i>1M</i> <b>--size-max</b>=<i>100M</i></dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--json</b>, <b>-j</b></dt> 
<dd>Output results in JSON format</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Enable verbose output with detailed result information</dd> 
<dt><b>--features</b></dt> 
<dd>List supported features and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Basic filename search dfm-searcher &quot;document&quot; /home/user</dd> 
 
<dd># Content search dfm-searcher --type=content &quot;hello world&quot; /home/user/Documents</dd> 
 
<dd># OCR search in images dfm-searcher --type=ocr &quot;screenshot&quot; /home/user/Pictures</dd> 
 
<dd># Realtime search with time filter dfm-searcher --method=realtime --time-last=7d &quot;report&quot; /home/user</dd> 
 
<dd># Semantic search: find recent images dfm-searcher --semantic &quot;recent 3 days images&quot; /home/user</dd> 
 
<dd># Semantic search with JSON output dfm-searcher -s -j &quot;content contains meeting notes&quot; /home/user</dd> 
 
<dd># Filename search with file size filter (1MB to 100MB) dfm-searcher --size-min=1M --size-max=100M &quot;video&quot; /home/user</dd>
</dl> <h3>Content Preview (on-demand):</h3>
<dl> 
 
<dd>dfm-searcher preview [&lt;keyword&gt;] &lt;path1&gt; [path2 ...] [--type=&lt;content|ocr&gt;] [--offset=&lt;n&gt;] [--max-preview=&lt;length&gt;] [-j] Fetch content snippets for specific files without running a full search. With keyword: returns snippet from the keyword match position (search starts at --offset). Without keyword: returns exact content starting from --offset (full content if --max-preview is omitted). Search type is auto-detected by file extension; use --type to force a specific index.</dd> 
 
<dd># Fetch highlighted snippet for a single file dfm-searcher preview &quot;hello&quot; /home/user/doc.txt</dd> 
 
<dd># Fetch full content (no keyword) dfm-searcher preview /home/user/doc.txt</dd> 
 
<dd># Read content from offset 100, 50 chars max dfm-searcher preview /home/user/doc.txt --offset=100 --max-preview=50 -j</dd> 
 
<dd># Search keyword from offset 150 dfm-searcher preview &quot;keyword&quot; /home/user/doc.txt --offset=150 -j</dd> 
 
<dd># Batch fetch highlighted snippets with JSON output dfm-searcher preview &quot;screenshot&quot; img1.png img2.png -j</dd> 
 
<dd># Force a specific search type dfm-searcher preview --type=ocr &quot;screenshot&quot; photo.png</dd>
</dl>
