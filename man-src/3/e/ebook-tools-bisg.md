---
title: "EBook::Tools::BISG(3)"
name: "ebook-tools-bisg"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-bisg/"
description: "EBook::Tools::BISG – Class for downloading information from the Book Industry Study Group webpages"
---

<p>EBook::Tools::BISG – Class for downloading information from the Book Industry Study Group webpages</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::BISG;
 my $bisg = EBook::Tools::BISG-&gt;new();
 $bisg-&gt;download_bisac;
 $bisg-&gt;save_bisac;
 say $bisg-&gt;bisac('fic000000');
 %bisac_codes = $bisg-&gt;bisac();</code></pre><h2>DEPENDENCIES</h2>
<ul> <li>&quot;DBI&quot; <p>This will also require a DBD of your choice. The default is to use a local SQLite store.</p> </li> <li>&quot;LWP&quot;</li> <li>&quot;Mojo::DOM&quot;</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new(%args)</h3>
<p>Instantiates a new Ebook::Tools::BISG object.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;baseurl&quot; <p>The base url of the bisg.org website or mirror to use.</p> </li> <li>&quot;dsn&quot; <p>The Perl::DBI Data Source Name. Defaults to a sqlite store named bisac.sqlite in the user config directory.</p> </li>
</ul> <h2>ACCESSOR METHODS</h2> <h3>bisac($code)</h3>
<p>Returns either the name matching a particular code (case-insensitive), or the hash of all BISAC codes and references with the keys in lower-case if no argument is provided.</p> <h3>find($regexp)</h3>
<p>Returns a list of all BISAC values (names) where either the key or the value for that entry matches a case-insensitive regular expression. If no argument is specified, or it is just '.', then the entire list is returned.</p> <h2>MODIFIER METHODS</h2> <h3>download_bisac()</h3>
<p>Downloads the BISAC codes from the BISG website and converts them into a hash. Codes and obsolete entries are lowercased and made the keys, the values will be the official names they map to.</p> <h3>load_bisac()</h3>
<p>Load the BISAC codes from the specified database into the hash. This is called automatically by <b>new()</b>.</p>
<p>If the load fails, nothing will happen (silently!), so the only way to tell is to check to see if you have a populated hash afterwards.</p> <h3>save_bisac()</h3>
<p>Save the BISAC codes in the hash to the database. This will destroy any existing table named bisac_codes.</p>
<p>Croaks on failure.</p>
