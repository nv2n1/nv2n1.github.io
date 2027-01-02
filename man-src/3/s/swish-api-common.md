---
title: "SWISH::API::Common(3)"
name: "swish-api-common"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swish-api-common/"
description: "SWISH::API::Common – SWISH Document Indexing Made Easy"
---

<p>SWISH::API::Common – SWISH Document Indexing Made Easy</p> <h2>SYNOPSIS</h2>
<pre><code>    use SWISH::API::Common;
    my $swish = SWISH::API::Common-&gt;new();
        # Index all files in a directory and its subdirectories
    $swish-&gt;index("/usr/local/share/doc");
        # After indexing once (it's persistent), fire up as many
        # queries as you like:
        # Search documents containing both "swish" and "install"
    for my $hit ($swish-&gt;search("swish AND install")) {
        print $hit-&gt;path(), "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SWISH::API::Common&quot; offers an easy interface to the Swish index engine. While SWISH::API offers a complete API, &quot;SWISH::API::Common&quot; focusses on ease of use.</p>
<p>THIS MODULE IS CURRENTLY UNDER DEVELOPMENT. THE API MIGHT CHANGE AT ANY TIME.</p>
<p>Currently, &quot;SWISH::API::Common&quot; just allows for indexing documents in a single directory and any of its subdirectories. Also, don't run <b>index()</b> and <b>search()</b> in parallel yet.</p> <h2>INSTALLATION</h2>
<p>&quot;SWISH::API::Common&quot; requires &quot;SWISH::API&quot; and the swish engine to be installed. Please download the latest release from</p>

<pre>    http://swish-e.org/distribution/swish-e-2.4.3.tar.gz
</pre>
<p>and untar it, type</p>

<pre>    ./configure
    make
    make install
</pre>
<p>and then install SWISH::API which is contained in the distribution:</p>

<pre>    cd perl
    perl Makefile.PL
    make 
    make install
</pre> <h3>METHODS</h3>
<dl> 
<dt>$sw = SWISH::API::Common-&gt;<b>new()</b></dt> 
<dd>Constructor. Takes many options, but the defaults are usually fine. <p>Available options and their defaults:</p>  <pre>        # Where SWISH::API::Common stores index files etc.
    swish_adm_dir   &quot;$ENV{HOME}/.swish-common&quot;
        # The path to swish-e, relative is OK
    swish_exe       &quot;swish-e&quot;
        # Swish index file
    swish_idx_file  &quot;$self-&gt;{swish_adm_dir}/default.idx&quot;
        # Swish configuration file
    swish_cnf_file  &quot;$self-&gt;{swish_adm_dir}/default.cnf&quot;
        # SWISH Stemming
    swish_fuzzy_indexing_mode =&gt; &quot;Stemming_en&quot;
        # Maximum amount of data (in bytes) extracted
        # from a single file
    file_len_max 100_000
        # Preserve every indexed file's atime
    atime_preserve
    </pre> </dd> 
<dt>$sw-&gt;index($dir, ...)</dt> 
<dd>Generate a new index of all text documents under directory $dir. One <br/> or more directories can be specified.</dd> 
<dt>$sw-&gt;search(&quot;foo AND bar&quot;);</dt> 
<dd>Searches the index, using the given search expression. Returns a list hits, which can be asked for their path:  <pre>        # Search documents containing 
        # both &quot;foo&quot; and &quot;bar&quot;
    for my $hit ($swish-&gt;search(&quot;foo AND bar&quot;)) {
        print $hit-&gt;path(), &quot;\n&quot;;
    }
    </pre> </dd> 
<dt>index_remove</dt> 
<dd>Permanently delete the current index.</dd>
</dl> <h2>TODO List</h2>
<pre>    * More than one index directory
    * Remove documents from index
    * Iterator for search hits
</pre> <h2>LEGALESE</h2>
<p>Copyright 2005 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2005, Mike Schilli &lt;cpan@perlmeister.com&gt;</p>
