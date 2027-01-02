---
title: "ORLite::Mirror(3)"
name: "orlite-mirror"
section: "3"
letter: "o"
url: "/docs/linux/man/3-orlite-mirror/"
description: "ORLite::Mirror – Extend ORLite to support remote SQLite databases"
---

<p>ORLite::Mirror – Extend ORLite to support remote SQLite databases</p> <h2>SYNOPSIS</h2>
<pre><code>  # Regular ORLite on a readonly SQLite database
  use ORLite 'path/mydb.sqlite';
  
  # The equivalent for a remote (optionally compressed) SQLite database
  use ORLite::Mirror 'http://myserver/path/mydb.sqlite.gz';
  
  # All available additional options specified
  use ORLite::Mirror {
      url           =&gt; 'http://myserver/path/mydb.sqlite.gz',
      maxage        =&gt; 3600,
      show_progress =&gt; 1,
      env_proxy     =&gt; 1,
      prune         =&gt; 1,
      index         =&gt; [
          'table1.column1',
          'table1.column2',
      ],
  };</code></pre><h2>DESCRIPTION</h2>
<p>ORLite provides a readonly ORM API when it loads a readonly SQLite database from your local system.</p>
<p>By combining this capability with LWP, ORLite::Mirror goes one step better and allows you to load a SQLite database from any arbitrary URI in readonly form as well.</p>
<p>As demonstrated in the synopsis above, you using ORLite::Mirror in the same way, but provide a URL instead of a file name.</p>
<p>If the URL explicitly ends with a '.gz' or '.bz2' then ORLite::Mirror will decompress the file before loading it.</p> <h2>OPTIONS</h2>
<p><b>ORLite::Mirror</b> adds an extensive set of options to those provided by the underlying ORLite library.</p> <h3>url</h3>
<p>The compulsory &quot;url&quot; parameter should be a string containing the remote location of the SQLite database we will be mirroring.</p>
<p><b>ORLite::Mirror</b> supports downloading the database compressed, and then transparently decompressing the file locally. Compression support is controlled by the extension on the remote database.</p>
<p>The extensions &quot;.gz&quot; (for gunzip) and &quot;.bz2&quot; (for bunzip2) are currently supported.</p> <h3>maxage</h3>
<p>The optional &quot;maxage&quot; parameter controls how often <b>ORLite::Mirror</b> should check the remote server to see if the data has been updated.</p>
<p>This allows programs using the database to start quickly the majority of the time, but continue to receive automatic updates periodically.</p>
<p>The value is the number of integer seconds we should avoid checking the remote server for. The default is 86400 seconds (one 24 hour day).</p> <h3>show_progress</h3>
<p>The optional &quot;show_progress&quot; parameter will be passed through to the underlying LWP::UserAgent that will fetch the remote database file.</p>
<p>When set to true, it causes a progress bar to be displayed on the terminal as the database file is downloaded.</p> <h3>env_proxy</h3>
<p>The optional &quot;env_proxy&quot; parameter will be passed through to the underlying LWP::UserAgent that will fetch the remote database file.</p>
<p>When set to true, it causes LWP::UserAgent to read the location of a proxy server from the environment.</p> <h3>prune</h3>
<p>The optional &quot;prune&quot; parameter should be used when the surrounding program wants to avoid leaving files on the host system.</p>
<p>It causes any files or directories created during the operation of <b>ORLite::Mirror</b> to be deleted on program exit at &quot;END&quot;-time.</p> <h3>index</h3>
<p>One challenge when distributing SQLite database is the quantity of data store on disk to support the indexes on your database.</p>
<p>For a moderately indexed database where all primary and foreign key columns have indexes, the amount of data in the indexes can be nearly as large as the data stored for the tables themselves.</p>
<p>Because each user of the database module will be interested in different things, the indexes that the original creator chooses to place on the database may not even be used at all and other valuable indexes may not exist at all.</p>
<p>To allow sufficiently flexibility, we recommend that SQLite database be distributed without any indexes. This greatly reduces the file size and download time for the database file.</p>
<p>The optional &quot;index&quot; parameter should then be used by each different consumer of that module to index just the columns that are of specific interest and will be used in the queries that will be run on the database.</p>
<p>The value should be set to an &quot;ARRAY&quot; reference containing a list of column names in &quot;tablename.columnname&quot; form.</p>

<pre>  index =&gt; [
      'table1.column1',
      'table1.column2',
  ],
</pre> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=ORLite-Mirror&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
