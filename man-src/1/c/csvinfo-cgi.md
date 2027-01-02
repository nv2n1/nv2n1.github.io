---
title: "csvinfo.cgi(1)"
name: "csvinfo-cgi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvinfo-cgi/"
description: "csvinfo.cgi – CGI program to show host information from a CSV file"
---

<p>csvinfo.cgi – CGI program to show host information from a CSV file</p> <h2>SYNOPSIS</h2>
<pre><code>csvinfo.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>csvinfo.cgi</b> is invoked as a CGI script via the csvinfo.sh CGI wrapper. Based on the parameters it receives, it searches a comma- separated file for the matching host, and presents the information found as a table.</p>
<p>csvinfo.cgi is passed a QUERY_STRING environment variable with the following parameters:</p>
<p> <br/> key (string to search for, typically hostname) <br/> column (columnnumber to search - default 0) <br/> db (name of the CSV database file in $XYMONHOME/etc/, default hostinfo.csv) <br/> delimiter (delimiter character for columns, default semi-colon)</p>
<p>CSV files are easily created from e.g. spreadsheets, by exporting them in CSV format. You should have one host per line, with the first line containing the column headings. Despite their name, the default delimiter for CSV files is the semi-colon - if you need a different delimiter, invoke csvinfo.cgi with the &quot;delimiter=&lt;character&gt;&quot; in the query string.</p>
 <h2>Example usage</h2>
<p>This example shows how you can use the csvinfo CGI. It assumes you have a CSV-formatted file with information about the hosts stored as $XYMONHOME/etc/hostinfo.csv, and the hostname is in the first column of the file.</p>

<dl> 
<dt>Use with the xymongen --docurl</dt> 
<dd>The --docurl option to <i>xymongen(1)</i> sets up all of the hostnames on your Xymon webpages to act as links to a CGI script. To invoke the csvinfo CGI script, run xymongen with the option <p> <br/> --docurl=/cgi-bin/csvinfo.sh?db=hostinfo.csv&amp;key=%s</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5), xymongen(1)</p>
