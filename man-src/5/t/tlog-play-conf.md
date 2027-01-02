---
title: "tlog-play.conf(5)"
name: "tlog-play-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tlog-play-conf/"
description: "tlog-play.conf – tlog-play configuration file"
---

<p>tlog-play.conf – tlog-play configuration file</p>
 <h2>DESCRIPTION</h2>
<p><b>tlog-play.conf</b> is a JSON-format configuration file for <b>tlog-play</b> program. Contrary to the strict JSON specification, both C and C++ style comments are allowed in the file.</p>
<p>The file must contain a single JSON object with the objects and fields described below. Some of them are optional and assume a default value. Those that do require a value can still be omitted and specified to <b>tlog-play</b> via command-line options.</p>
 <h2>OBJECTS AND FIELDS</h2> <h3>Root object</h3>
<dl> 
<dt>reader (string)</dt> 
<dd>The type of &quot;log reader&quot; to use for retrieving log messages. The chosen reader needs to be configured using its own dedicated parameters. <p>One of: &quot;file&quot;, &quot;journal&quot;, &quot;es&quot; <br/> Default: &quot;file&quot;</p> </dd> 
<dt>file (object)</dt> 
<dd>File reader object, see below.</dd> 
<dt>es (object)</dt> 
<dd>Elasticsearch reader object, see below.</dd> 
<dt>journal (object)</dt> 
<dd>Systemd journal reader object, see below.</dd> 
<dt>persist (boolean)</dt> 
<dd>If true, ignore any keyboard-generated signals and the quit key. <p>Default: false</p> </dd> 
<dt>lax (boolean)</dt> 
<dd>If true, ignore missing (dropped, or lost) log messages. Otherwise report an error and abort when a message is missing. <p>Default: false</p> </dd>
</dl> <h3>file - File reader object</h3>
<dl> 
<dt>path (string)</dt> 
<dd>The path to the file the &quot;file&quot; reader should read logs from. <p>No default.</p> </dd> 
<dt>match (string)</dt> 
<dd>The recording id of the recording the &quot;file&quot; reader should seek to for playback. <p>No default.</p> </dd>
</dl> <h3>es - Elasticsearch reader object</h3>
<dl> 
<dt>baseurl (string)</dt> 
<dd>The base URL to request Elasticsearch through. Should not contain query (?...) or fragment (#...) parts. <p>No default.</p> </dd> 
<dt>query (string)</dt> 
<dd>The query string to send to Elasticsearch <p>No default.</p> </dd> 
<dt>verbose (boolean)</dt> 
<dd>If true, enable verbose output on Elasticsearch HTTP client. <p>Default: false</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>A configuration specifying only the reader:</dt> 
<dd> <pre>{
    &quot;reader&quot;: &quot;file&quot;
}</pre>  </dd> 
<dt>A configuration specifying Elasticsearch reader, along with the base URL.</dt> 
<dd> <pre>{
    &quot;reader&quot;: &quot;es&quot;
    &quot;es&quot; : {
        &quot;baseurl&quot;: &quot;http://localhost:9200/tlog/tlog/_search&quot;
    }
}</pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>tlog-play(8), http://json.org/</p>
 <h2>AUTHOR</h2>
<p>Nikolai Kondrashov &lt;spbnick@gmail.com&gt;</p>
