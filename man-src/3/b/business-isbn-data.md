---
title: "Business::ISBN::Data(3)"
name: "business-isbn-data"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-isbn-data/"
description: "Business::ISBN::Data – data pack for Business::ISBN"
---

<p>Business::ISBN::Data – data pack for Business::ISBN</p> <h2>SYNOPSIS</h2>
<pre><code>see Business::ISBN</code></pre><h2>DESCRIPTION</h2>
<p>You don't need to load this module yourself in most cases. Business::ISBN will load it when it loads. You must use Business::ISBN 3.005 or later because the data structure changed slightly to fix a bug with ISBN13 prefixes.</p>
<p>These data are generated from the <i>RangeMessage.xml</i> file provided by the ISBN Agency. The distributed version matches the date in the version for this module. You can retrieve this yourself at &lt;https://www.isbn-international.org/range_file_generation&gt;. This file is included as part of the distribution and should be installed at <i>~lib/Business/ISBN/Data/RangeMessage.xml</i>.</p>
<p>If you want to use a different <i>RangeMessage.xml</i> file, you can set the &quot;ISBN_RANGE_MESSAGE&quot; environment variable to the alternate location before you load &quot;Business::ISBN&quot;. This way, you can use the latest (or even earlier) data without having to install something new or wait for an update to this module.</p>
<p>If the default <i>RangeMessage.xml</i> or your alternate one is not available, the module falls back to data included in <i>Data.pm</i>. However, that data are likely to be older. If it does not find that file, it looks for <i>RangeMessage.xml</i> in the current directory.</p>
<p>The data are in %Business::ISBN::country_data (although the &quot;country&quot; part is historical). If you want to see where the data are from, check $Business::ISBN::country_data{_source}.</p> <h3>Packaging this module</h3>
<p>The included <i>RangeMessage.xml</i> is in under <i>lib/</i> at the same level as <i>Data.pm</i>. The same data exist as the default data in the code, so you don't need to pass along the distributed <i>RangeMessage.xml</i>. However, you can include a newer <i>RangeMessage.xml</i>.</p>
<p>With PAR, you can add extra files to the archive with &quot;-a&quot;. Put the new file somewhere the module will find it (or use &quot;ISBN_RANGE_MESSAGE&quot; to lead it there):</p>

<pre>        pp ... -a '..../RangeMessage.xml;RangeMessage.xml'
</pre>
<p>If you put the <i>RangeMessage.xml</i> in the current working directory of the application, the module should find it.</p> <h3>Updating the default data</h3>
<p>In the repo, find the <i>examples/make_default_data.pl</i> program. Run that against the latest <i>RangeMessage.xml</i>:</p>

<pre>        % perl -Ilib examples/make_default_data.pl RangeMessage.xml
</pre>
<p>That produces the code you need to replace in the module. Check that that data aren't weird: sometimes the group names have errors or oddities. The program handles escaping single quotes and trimming white space.</p> <h2>SOURCE AVAILABILITY</h2>
<p>This module lives in a Github repository:</p>

<pre>        https://github.com/briandfoy/business-isbn-data
</pre>
<p>You are probably also interested in the module that uses it:</p>

<pre>        https://github.com/briandfoy/business-isbn
</pre>
<p>If you have something to add, create a fork on Github and send a pull request.</p> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p>
<p>Yakov Shafranovich updated the data in October 2008.</p>
<p>Daniel Jakubik updated the data in July 2012.</p>
<p>Markus Spann suggested looking for <i>RangeMessage.xml</i> in the current directory to make it work with Perl app bundlers.</p>
<p>Josef Moravec &quot;&lt;josef.moravec@gmail.com&gt;&quot; updated the data in January 2019.</p>
<p>Peter Williams fixed a serious issue with ISBN-13 (GitHub #5). You must use Business::ISBN 3.005 or later because the data structure changed.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2026, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>You may redistribute this under the terms of the Artistic License 2.0.</p>
