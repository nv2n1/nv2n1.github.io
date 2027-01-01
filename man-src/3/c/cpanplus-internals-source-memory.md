---
title: "CPANPLUS::Internals::Source::Memory(3)"
name: "cpanplus-internals-source-memory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-source-memory/"
description: "CPANPLUS::Internals::Source::Memory – In memory implementation"
---

<p>CPANPLUS::Internals::Source::Memory – In memory implementation</p> <h3>$cb-&gt;__memory_retrieve_source(name =&gt; $name, [path =&gt; $path, uptodate =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>This method retrieves a <i>storable</i>d tree identified by $name.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>name</dt> 
<dd>The internal name for the source file to retrieve.</dd> 
<dt>uptodate</dt> 
<dd>A flag indicating whether the file-cache is up-to-date or not.</dd> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd>
</dl>
<p>Will get information from the config file by default.</p>
<p>Returns a tree on success, false on failure.</p> <h3>$cb-&gt;__memory_save_source([verbose =&gt; BOOL, path =&gt; $path])</h3>
<p>This method saves all the parsed trees in <i>storable</i>d format if &quot;Storable&quot; is available.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd>
</dl>
<p>Will get information from the config file by default.</p>
<p>Returns true on success, false on failure.</p>
