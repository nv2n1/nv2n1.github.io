---
title: "CPANPLUS::Internals::Fetch(3)"
name: "cpanplus-internals-fetch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-fetch/"
description: "CPANPLUS::Internals::Fetch – internals for fetching files"
---

<p>CPANPLUS::Internals::Fetch – internals for fetching files</p> <h2>SYNOPSIS</h2>
<pre><code>    my $output = $cb-&gt;_fetch(
                        module      =&gt; $modobj,
                        fetchdir    =&gt; '/path/to/save/to',
                        verbose     =&gt; BOOL,
                        force       =&gt; BOOL,
                    );
    $cb-&gt;_add_fail_host( host =&gt; 'foo.com' );
    $cb-&gt;_host_ok(       host =&gt; 'foo.com' );</code></pre><h2>DESCRIPTION</h2>
<p>CPANPLUS::Internals::Fetch fetches files from either ftp, http, file or rsync mirrors.</p>
<p>This is the rough flow:</p>

<pre>    $cb-&gt;_fetch
        Delegate to File::Fetch;
</pre>  <h2>$path = _fetch( module =&gt; $modobj, [fetchdir =&gt; '/path/to/save/to', fetch_from =&gt; 'scheme://path/to/fetch/from', verbose =&gt; BOOL, force =&gt; BOOL, prefer_bin =&gt; BOOL, ttl =&gt; $seconds] )</h2>
<p>&quot;_fetch&quot; will fetch files based on the information in a module object. You always need a module object. If you want a fake module object for a one-off fetch, look at &quot;CPANPLUS::Module::Fake&quot;.</p>
<p>&quot;fetchdir&quot; is the place to save the file to. Usually this information comes from your configuration, but you can override it expressly if needed.</p>
<p>&quot;fetch_from&quot; lets you specify an URI to get this file from. If you do not specify one, your list of configured hosts will be probed to download the file from.</p>
<p>&quot;force&quot; forces a new download, even if the file already exists.</p>
<p>&quot;verbose&quot; simply indicates whether or not to print extra messages.</p>
<p>&quot;prefer_bin&quot; indicates whether you prefer the use of commandline programs over perl modules. Defaults to your corresponding config setting.</p>
<p>&quot;ttl&quot; (in seconds) indicates how long a cached copy is valid for. If the fetch time of the local copy is within the ttl, the cached copy is returned. Otherwise, the file is refetched.</p>
<p>&quot;_fetch&quot; figures out, based on the host list, what scheme to use and from there, delegates to &quot;File::Fetch&quot; do the actual fetching.</p>
<p>Returns the path of the output file on success, false on failure.</p>
<p>Note that you can set a &quot;blacklist&quot; on certain methods in the config. Simply add the identifying name of the method (ie, &quot;lwp&quot;) to: <br/> $conf-&gt;_set_fetch( blacklist =&gt; ['lwp'] );</p>
<p>And the &quot;LWP&quot; function will be skipped by &quot;File::Fetch&quot;.</p> <h3>_add_fail_host( host =&gt; $host_hashref )</h3>
<p>Mark a particular host as bad. This makes &quot;CPANPLUS::Internals::Fetch&quot; skip it in fetches until this cache is flushed.</p> <h3>_host_ok( host =&gt; $host_hashref )</h3>
<p>Query the cache to see if this host is ok, or if it has been flagged as bad.</p>
<p>Returns true if the host is ok, false otherwise.</p>
