---
title: "urlwatch-filters(5)"
name: "urlwatch-filters"
section: "5"
letter: "u"
url: "/docs/linux/man/5-urlwatch-filters/"
description: "urlwatch-filters – Filtering output and diff data of urlwatch jobs"
---

<p>urlwatch-filters – Filtering output and diff data of urlwatch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>urlwatch --edit</code></pre><h2>DESCRIPTION</h2>
<p>Each job can have two filter stages configured, with one or more filters processed after each other:</p> <ul> <li>Applied to the downloaded page before diffing the changes (<b>filter</b>)</li> <li>Applied to the diff result before reporting the changes (<b>diff_filter</b>)</li>
</ul><p>While creating your filter pipeline, you might want to preview what the filtered output looks like. You can do so by first configuring your job and then running urlwatch with the <b>--test-filter</b> command, passing in the index (from <b>--list</b>) or the URL/location of the job to be tested:</p> 
<pre>urlwatch --test-filter 1   # Test the first job in the list
urlwatch --test-filter https://example.net/  # Test the job with the given URL
</pre>
<p>The output of this command will be the filtered plaintext of the job, this is the output that will (in a real urlwatch run) be the input to the diff algorithm.</p>
<p>The <b>filter</b> is only applied to new content, the old content was already filtered when it was retrieved. This means that changes to <b>filter</b> are not visible when reporting unchanged contents (see <i>Display</i> for details), and the diff output will be between (old content with filter at the time old content was retrieved) and (new content with current filter).</p>
<p>Once urlwatch has collected at least 2 historic snapshots of a job (two different states of a webpage) you can use the command-line option <b>--test-diff-filter</b> to test your <b>diff_filter</b> settings; this will use historic data cached locally.</p> <h2>BUILT-IN FILTERS</h2>
<p>The list of built-in filters can be retrieved using:</p> 
<pre>urlwatch --features
</pre>
<p>At the moment, the following filters are built-in:</p> <ul> <li><b>beautify</b>: Beautify HTML</li> <li><b>css</b>: Filter XML/HTML using CSS selectors</li> <li><b>csv2text</b>: Convert CSV to plaintext</li> <li><b>element-by-class</b>: Get all HTML elements by class</li> <li><b>element-by-id</b>: Get an HTML element by its ID</li> <li><b>element-by-style</b>: Get all HTML elements by style</li> <li><b>element-by-tag</b>: Get an HTML element by its tag</li> <li><b>format-json</b>: Convert to formatted json</li> <li><b>grep</b>: Filter only lines matching a regular expression</li> <li><b>grepi</b>: Remove lines matching a regular expression</li> <li><b>hexdump</b>: Convert binary data to hex dump format</li> <li><b>html2text</b>: Convert HTML to plaintext</li> <li><b>pdf2text</b>: Convert PDF to plaintext</li> <li><b>pretty-xml</b>: Pretty-print XML</li> <li><b>ical2text</b>: Convert <i>iCalendar</i> &lt;<b>https://en.wikipedia.org/wiki/ICalendar</b>&gt; to plaintext</li> <li><b>ocr</b>: Convert text in images to plaintext using Tesseract OCR</li> <li><b>re.sub</b>: Replace text with regular expressions using Python's re.sub</li> <li><b>re.findall</b>: Find all non-overlapping matches using Python's re.findall</li> <li><b>reverse</b>: Reverse input items</li> <li><b>sha1sum</b>: Calculate the SHA-1 checksum of the content</li> <li><b>shellpipe</b>: Filter using a shell command</li> <li><b>sort</b>: Sort input items</li> <li><b>remove-duplicate-lines</b>: Remove duplicate lines (case sensitive)</li> <li><b>strip</b>: Strip leading and trailing whitespace</li> <li><b>striplines</b>: Strip leading and trailing whitespace in each line</li> <li><b>xpath</b>: Filter XML/HTML using XPath expressions</li> <li><b>jq</b>: Filter, transform and extract values from JSON</li>
</ul><h2>PICKING OUT ELEMENTS FROM A WEBPAGE</h2>
<p>You can pick only a given HTML element with the built-in filter, for example to extract <b>&lt;div id=&quot;something&quot;&gt;.../&lt;div&gt;</b> from a page, you can use the following in your <b>urls.yaml</b>:</p> 
<pre>url: http://example.org/idtest.html
filter:
  - element-by-id: something
</pre>
<p>Also, you can chain filters, so you can run html2text on the result:</p> 
<pre>url: http://example.net/id2text.html
filter:
  - element-by-id: something
  - html2text
</pre>
<h2>CHAINING MULTIPLE FILTERS</h2>
<p>The example urls.yaml file also demonstrates the use of built-in filters, here 3 filters are used: html2text, line-grep and whitespace removal to get just a certain info field from a webpage:</p> 
<pre>url: https://example.net/version.html
filter:
  - html2text
  - grep: &quot;Current.*version&quot;
  - strip
</pre>
<h2>EXTRACTING ONLY THE &lt;BODY&gt; TAG OF A PAGE</h2>
<p>If you want to extract only the body tag you can use this filter:</p> 
<pre>url: https://example.org/bodytag.html
filter:
  - element-by-tag: body
</pre>
<h2>FILTERING BASED ON AN XPATH EXPRESSION</h2>
<p>To filter based on an <i>XPath</i> &lt;<b>https://www.w3.org/TR/1999/REC-xpath-19991116/</b>&gt; expression, you can use the <b>xpath</b> filter like so:</p> 
<pre>url: https://example.net/xpath.html
filter:
  - xpath: /html/body/marquee
</pre>
<p>This filters only the <b>&lt;marquee&gt;</b> elements directly below the <b>&lt;body&gt;</b> element, which in turn must be below the <b>&lt;html&gt;</b> element of the document, stripping out everything else.</p>
<p>See Microsoft’s <i>XPath Examples</i> &lt;<b>https://msdn.microsoft.com/en-us/library/ms256086(v=vs.110).aspx</b>&gt; page for some other examples. You can also find an XPath of an <b>&lt;html&gt;</b> node in the Chromium/Google Chrome developer tools by right clicking on the node and selecting <b>copy XPath</b>.</p> <h2>FILTERING BASED ON CSS SELECTORS</h2>
<p>To filter based on a <i>CSS</i> <i>selector</i> &lt;<b>https://www.w3.org/TR/2011/REC-css3-selectors-20110929/</b>&gt;, you can use the <b>css</b> filter like so:</p> 
<pre>url: https://example.net/css.html
filter:
  - css: ul#groceries &gt; li.unchecked
</pre>
<p>This would filter only <b>&lt;li class=&quot;unchecked&quot;&gt;</b> tags directly below <b>&lt;ul id=&quot;groceries&quot;&gt;</b> elements.</p>
<p>Some limitations and extensions exist as explained in <i>cssselect’s</i> <i>documentation</i> &lt;<b>https://cssselect.readthedocs.io/en/latest/#supported-selectors</b>&gt;.</p> <h2>USING XPATH AND CSS FILTERS WITH XML AND EXCLUSIONS</h2>
<p>By default, XPath and CSS filters are set up for HTML documents. However, it is possible to use them for XML documents as well (these examples parse an RSS feed and filter only the titles and publication dates):</p> 
<pre>url: https://example.com/blog/xpath-index.rss
filter:
  - xpath:
      path: '//item/title/text()|//item/pubDate/text()'
      method: xml
</pre>

<pre>url: http://example.com/blog/css-index.rss
filter:
  - css:
      selector: 'item &gt; title, item &gt; pubDate'
      method: xml
  - html2text: re
</pre>
<p>To match an element in an <i>XML</i> <i>namespace</i> &lt;<b>https://www.w3.org/TR/xml-names/</b>&gt;, use a namespace prefix before the tag name. Use a <b>:</b> to separate the namespace prefix and the tag name in an XPath expression, and use a <b>|</b> in a CSS selector.</p> 
<pre>url: https://example.net/feed/xpath-namespace.xml
filter:
  - xpath:
      path: '//item/media:keywords/text()'
      method: xml
      namespaces:
        media: http://search.yahoo.com/mrss/
</pre>

<pre>url: http://example.org/feed/css-namespace.xml
filter:
  - css:
      selector: 'item &gt; media|keywords'
      method: xml
      namespaces:
        media: http://search.yahoo.com/mrss/
  - html2text
</pre>
<p>Alternatively, use the XPath expression <b>//*[name()='&lt;tag_name&gt;']</b> to bypass the namespace entirely.</p>
<p>Another useful option with XPath and CSS filters is <b>exclude</b>. Elements selected by this <b>exclude</b> expression are removed from the final result. For example, the following job will not have any <b>&lt;a&gt;</b> tag in its results:</p> 
<pre>url: https://example.org/css-exclude.html
filter:
  - css:
      selector: body
      exclude: a
</pre>
<h2>LIMITING THE RETURNED ITEMS FROM A CSS SELECTOR OR XPATH</h2>
<p>If you only want to return a subset of the items returned by a CSS selector or XPath filter, you can use two additional subfilters:</p> <ul> <li><b>skip</b>: How many elements to skip from the beginning (default: 0)</li> <li><b>maxitems</b>: How many elements to return at most (default: no limit)</li>
</ul><p>For example, if the page has multiple elements, but you only want to select the second and third matching element (skip the first, and return at most two elements), you can use this filter:</p> 
<pre>url: https://example.net/css-skip-maxitems.html
filter:
  - css:
      selector: div.cpu
      skip: 1
      maxitems: 2
</pre>
<h3>Dealing with duplicated results</h3>
<p>If you get multiple results on one page, but you only expected one (e.g. because the page contains both a mobile and desktop version in the same HTML document, and shows/hides one via CSS depending on the viewport size), you can use <b>maxitems: 1</b> to only return the first item.</p> <h2>FIXING LIST REORDERINGS WITH CSS SELECTOR OR XPATH FILTERS</h2>
<p>In some cases, the ordering of items on a webpage might change regularly without the actual content changing. By default, this would show up in the diff output as an element being removed from one part of the page and inserted in another part of the page.</p>
<p>In cases where the order of items doesn't matter, it's possible to sort matched items lexicographically to avoid spurious reports when only the ordering of items changes on the page.</p>
<p>The subfilter for <b>css</b> and <b>xpath</b> filters is <b>sort</b>, and can be <b>true</b> or <b>false</b> (the default):</p> 
<pre>url: https://example.org/items-random-order.html
filter:
  - css:
      selector: span.item
      sort: true
</pre>
<h2>FILTERING PDF DOCUMENTS</h2>
<p>To monitor the text of a PDF file, you use the <i>pdf2text</i> filter. It requires the installation of the <i>pdftotext</i> &lt;<b>https://github.com/jalan/pdftotext/blob/master/README.md#pdftotext</b>&gt; library and any of its <i>OS-specific dependencies</i> &lt;<b>https://github.com/jalan/pdftotext/blob/master/README.md#os-dependencies</b>&gt;.</p>
<p>This filter <i>must</i> be the first filter in a chain of filters, since it consumes binary data and outputs text data.</p> 
<pre>url: https://example.net/pdf-test.pdf
filter:
  - pdf2text
  - strip
</pre>
<p>If the PDF file is password protected, you can specify its password:</p> 
<pre>url: https://example.net/pdf-test-password.pdf
filter:
  - pdf2text:
      password: urlwatchsecret
  - strip
</pre>
<h2>DEALING WITH CSV INPUT</h2>
<p>The <b>csv2text</b> filter can be used to turn CSV data to a prettier textual representation This is done by supplying a <b>format_string</b> which is a <i>python format string</i> &lt;<b>https://docs.python.org/3/library/string.html#format-string-syntax</b>&gt;.</p>
<p>If the CSV has a header, the format string should use the header names lowercased. For example, let's say we have a CSV file containing data like this:</p> 
<pre>Name;Company
Smith;Initech
Doe;Initech
</pre>
<p>A possible format string for the above CSV (note the lowercase keys):</p> 
<pre>Mr {name} works at {company}
</pre>
<p>If there is no header row, you will need to use the numeric array notation:</p> 
<pre>Mr {0} works at {1}
</pre>
<p>You can force the use of numeric indices with the flag <b>ignore_header</b>.</p>
<p>The key <b>has_header</b> can be used to force use the first line or first ignore the first line as header, otherwise <i>csv.Sniffer</i> &lt;<b>https://docs.python.org/3/library/csv.html#csv.Sniffer</b>&gt; will be used.</p> <h2>SORTING OF WEBPAGE CONTENT</h2>
<p>Sometimes a web page can have the same data between comparisons but it appears in random order. If that happens, you can choose to sort before the comparison.</p> 
<pre>url: https://example.net/sorting.txt
filter:
  - sort
</pre>
<p>The sort filter takes an optional <b>separator</b> parameter that defines the item separator (by default sorting is line-based), for example to sort text paragraphs (text separated by an empty line):</p> 
<pre>url: http://example.org/paragraphs.txt
filter:
  - sort:
      separator: &quot;\n\n&quot;
</pre>
<p>This can be combined with a boolean <b>reverse</b> option, which is useful for sorting and reversing with the same separator (using <b>%</b> as separator, this would turn <b>3%2%4%1</b> into <b>4%3%2%1</b>):</p> 
<pre>url: http://example.org/sort-reverse-percent.txt
filter:
  - sort:
      separator: '%'
      reverse: true
</pre>
<h2>REVERSING OF LINES OR SEPARATED ITEMS</h2>
<p>To reverse the order of items without sorting, the <b>reverse</b> filter can be used. By default it reverses lines:</p> 
<pre>url: http://example.com/reverse-lines.txt
filter:
  - reverse
</pre>
<p>This behavior can be changed by using an optional separator string argument (e.g. items separated by a pipe (<b>|</b>) symbol, as in <b>1|4|2|3</b>, which would be reversed to <b>3|2|4|1</b>):</p> 
<pre>url: http://example.net/reverse-separator.txt
filter:
  - reverse: '|'
</pre>
<p>Alternatively, the filter can be specified more verbose with a dict. In this example <b>&quot;\n\n&quot;</b> is used to separate paragraphs (items that are separated by an empty line):</p> 
<pre>url: http://example.org/reverse-paragraphs.txt
filter:
  - reverse:
      separator: &quot;\n\n&quot;
</pre>
<h2>WATCHING GITHUB RELEASES AND GITLAB TAGS</h2>
<p>This is an example how to watch the GitHub “releases” page for a given project for the latest release version, to be notified of new releases:</p> 
<pre>url: https://github.com/tulir/gomuks/releases
filter:
  - xpath:
      path: //*[@class=&quot;Link--primary Link&quot;]
      maxitems: 1
  - html2text:
</pre>
<p>This is the corresponding version for Github tags:</p> 
<pre>url: https://github.com/thp/urlwatch/tags
filter:
  - xpath:
      path: //*[@class=&quot;Link--primary Link&quot;]
      maxitems: 1
  - html2text:
</pre>
<p>and for Gitlab tags:</p> 
<pre>url: https://gitlab.com/chinstrap/gammastep/-/tags
filter:
  - xpath: (//a[contains(@class,&quot;item-title ref-name&quot;)])[1]
  - html2text
</pre>
<p>Alternatively, <b>jq</b> can be used for filtering:</p> 
<pre>url: https://api.github.com/repos/voxpupuli/puppet-rundeck/tags
filter:
  - jq: '.[0].name'
</pre>
<h2>FIND, REMOVE OR REPLACE TEXT USING REGULAR EXPRESSIONS</h2>
<p>You can use <b>re.sub</b> and <b>re.findall</b> to apply regular expressions.</p>
<p><b>re.sub</b> can be used to remove or replace all non-overlapping instances of matched text. The following example applies the filter 3 times:</p> <dl> 
<dt>1.</dt> 
<dd>Just specifying a string as the value will replace the matches with the empty string.</dd> 
<dt>2.</dt> 
<dd>Simple patterns can be replaced with another string using “pattern” as the expression and “repl” as the replacement.</dd> 
<dt>3.</dt> 
<dd>You can use groups (<b>()</b>) and back-reference them with <b>\1</b> (etc..) to put groups into the replacement string.</dd>
</dl><p><b>repl</b> defaults to the empty string, which will remove matched strings.</p> 
<pre>url: https://example.com/regex-substitute.html
filter:
    - re.sub: '\s*href=&quot;[^&quot;]*&quot;'
    - re.sub:
        pattern: '&lt;h1&gt;'
        repl: 'HEADING 1: '
    - re.sub:
        pattern: '&lt;/([^&gt;]*)&gt;'
        repl: '&lt;END OF TAG \1&gt;'
</pre>
<p><b>re.findall</b> can be used to find all non-overlapping matches of a regular expression. Each match is output on its own line. The following example applies the filter twice:</p> <dl> 
<dt>1.</dt> 
<dd>It uses a group (<b>()</b>) and back-reference (<b>\1</b>) to extract a date from the input string.</dd> 
<dt>2.</dt> 
<dd>It breaks the numbers in the date out into separate lines.</dd>
</dl><p>If <b>repl</b> is not specified, the full match will be included in the output.</p> 
<pre>url: https://example.com/regex-findall.html
filter:
    - re.findall:
        pattern: 'The next draw is on (\d{4}-\d{2}-\d{2}).'
        repl: '\1'
    - re.findall: '\d+'
</pre>
<p>Note: When using HTML or XML, it is usually better to use CSS selectors or XPATH expressions. HTML and XML <i>cannot be parsed</i> &lt;<b>https://stackoverflow.com/a/1732454/1047040</b>&gt; properly using regular expressions. If the CSS selector or XPATH cannot provide the targeted selection required, using an <b>html2text</b> filter first then using <b>re.findall</b> can be a good pattern.</p>
<p>If you want to enable flags (e.g. <b>re.MULTILINE</b>) in <b>re.sub</b> or <b>re.findall</b> filters, use an &quot;inline flag&quot;, here are some examples:</p> <ul> <li><b>re.MULTILINE</b>: <b>(?m)</b> (Makes <b>^</b> match start-of-line and <b>$</b> match end-of-line)</li> <li><b>re.DOTALL</b>: <b>(?s)</b> (Makes <b>.</b> also match a newline)</li> <li><b>re.IGNORECASE</b>: <b>(?i)</b> (Perform case-insensitive matching)</li>
</ul><p>This allows you, for example, to remove all leading spaces (only space character and tab):</p> 
<pre>url: http://example.com/leading-spaces.txt
filter:
  - re.sub: '(?m)^[ \t]*'
</pre>
<h2>USING A SHELL SCRIPT AS A FILTER</h2>
<p>While the built-in filters are powerful for processing markup such as HTML and XML, in some cases you might already know how you would filter your content using a shell command or shell script. The <b>shellpipe</b> filter allows you to start a shell and run custom commands to filter the content.</p>
<p>The text data to be filtered will be written to the standard input (<b>stdin</b>) of the shell process and the filter output will be taken from the shell's standard output (<b>stdout</b>).</p>
<p>For example, if you want to use <b>grep</b> tool with the case insensitive matching option (<b>-i</b>) and printing only the matching part of the line (<b>-o</b>), you can specify this as <b>shellpipe</b> filter:</p> 
<pre>url: https://example.net/shellpipe-grep.txt
filter:
  - shellpipe: &quot;grep -i -o 'price: &lt;span&gt;.*&lt;/span&gt;'&quot;
</pre>
<p>This feature also allows you to use <b><a href="/docs/linux/man/1-sed/">sed</a>(1)</b>, <b><a href="/docs/linux/man/1-awk/">awk</a>(1)</b> and <b><a href="/docs/linux/man/1-perl/">perl</a>(1)</b> one-liners for text processing (of course, any text tool that works in a shell can be used). For example, this <b><a href="/docs/linux/man/1-awk/">awk</a>(1)</b> one-liner prepends the line number to each line:</p> 
<pre>url: https://example.net/shellpipe-awk-oneliner.txt
filter:
  - shellpipe: awk '{ print FNR &quot; &quot; $0 }'
</pre>
<p>You can also use a multi-line command for a more sophisticated shell script (<b>|</b> in YAML denotes the start of a text block):</p> 
<pre>url: https://example.org/shellpipe-multiline.txt
filter:
  - shellpipe: |
      FILENAME=`mktemp`
      # Copy the input to a temporary file, then pipe through awk
      tee $FILENAME | awk '/The numbers for (.*) are:/,/The next draw is on (.*)./'
      # Analyze the input file in some other way
      echo &quot;Input lines: $(wc -l $FILENAME | awk '{ print $1 }')&quot;
      rm -f $FILENAME
</pre>
<p>Within the <b>shellpipe</b> script, two environment variables will be set for further customization (this can be useful if you have an external shell script file that is used as filter for multiple jobs, but needs to treat each job in a slightly different way):</p>
<table style="border-top-style: solid;"> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Environment variable</td> <td style="border-right-style: solid;">Contents</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$URLWATCH_JOB_NAME</b></td> <td style="border-right-style: solid;">The name of the job (<b>name</b> key in jobs YAML)</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$URLWATCH_JOB_LOCATION</b></td> <td style="border-right-style: solid;">The URL of the job, or command line (for shell jobs)</td> </tr>
</table> <h2>CONVERTING TEXT IN IMAGES TO PLAINTEXT</h2>
<p>The <b>ocr</b> filter uses the <i>Tesseract OCR engine</i> &lt;<b>https://github.com/tesseract-ocr</b>&gt; to convert text in images to plain text. It requires two Python modules to be installed: <i>pytesseract</i> &lt;<b>https://github.com/madmaze/pytesseract</b>&gt; and <i>Pillow</i> &lt;<b>https://python-pillow.org</b>&gt;. Any file formats supported by Pillow (PIL) are supported.</p>
<p>This filter <i>must</i> be the first filter in a chain of filters, since it consumes binary data and outputs text data.</p> 
<pre>url: https://example.net/ocr-test.png
filter:
  - ocr:
      timeout: 5
      language: eng
  - strip
</pre>
<p>The subfilters <b>timeout</b> and <b>language</b> are optional:</p> <ul> <li><b>timeout</b>: Timeout for the recognition, in seconds (default: 10 seconds)</li> <li><b>language</b>: Text language (e.g. <b>fra</b> or <b>eng+fra</b>, default: <b>eng</b>)</li>
</ul><h2>FILTERING JSON RESPONSE DATA USING JQ SELECTORS</h2>
<p>The <b>jq</b> filter uses the Python bindings for <i>jq</i> &lt;<b>https://stedolan.github.io/jq/</b>&gt;, a lightweight JSON processor. Use of this filter requires the optional <i>jq Python module</i> &lt;<b>https://github.com/mwilliamson/jq.py</b>&gt; to be installed.</p> 
<pre>url: https://example.net/jobs.json
filter:
   - jq:
      query: '.[].title'
</pre>
<p>The subfilter <b>query</b> is optional:</p> <dl> 
<dt>•</dt> 
<dd><b>query</b>: A valid <b>jq</b> filter string.</dd>
</dl><p>Supports aggregations, selections, and the built-in operators like <b>length</b>. For more information on the operations permitted, see the <i>jq Manual</i> &lt;<b>https://stedolan.github.io/jq/manual/</b>&gt;.</p> <h2>FILES</h2>
<p><b>$XDG_CONFIG_HOME/urlwatch/urls.yaml</b></p> <h2>SEE ALSO</h2>
<p><b>urlwatch(1)</b>, <b>urlwatch-intro(5)</b>, <b>urlwatch-jobs(5)</b></p> <h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
