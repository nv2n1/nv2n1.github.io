---
title: "JavaScript::QuickJS::Date(3)"
name: "javascript-quickjs-date"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript-quickjs-date/"
description: "JavaScript::QuickJS::Date – JavaScript `Date` in Perl"
---

<p>JavaScript::QuickJS::Date – JavaScript `Date` in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    my $date = JavaScript::QuickJS-&gt;new()-&gt;eval("new Date()");
    binmode \*STDOUT, ':encoding(utf-8)';
    print $date-&gt;toISOString();</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a JavaScript Date &lt;https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date&gt; instance in Perl.</p>
<p>This class is not instantiated directly.</p> <h2>METHODS</h2>
<p>All correspond to their JavaScript equivalents:</p>
<dl> 
<dt>•</dt> 
<dd>Getters:</dd>
</dl> <ul> <li>getFullYear(), getMonth(), getDate(), getHours(), getMinutes(), getSeconds(), getMilliseconds(), getDay()</li> <li>UTC variants of the above: getUTCFullYear(), getUTCMonth(), getUTCDate(), getUTCHours(), getUTCMinutes(), getUTCSeconds(), getUTCMilliseconds(), getUTCDay()</li> <li>Stringification: toString(), toUTCString(), toGMTString(), toISOString(), toDateString(), toTimeString(), toLocaleString(), toLocaleDateString(), toLocaleTimeString(), toJSON()</li> <li>getTime(), getTimezoneOffset()</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Setters:</dd>
</dl> <ul> <li>setFullYear(), setMonth(), setDate(), setHours(), setMinutes(), setSeconds(), setMilliseconds()</li> <li>UTC variants of the above: setUTCFullYear(), setUTCMonth(), setUTCDate(), setUTCHours(), setUTCMinutes(), setUTCSeconds(), setUTCMilliseconds()</li>
</ul> 
<p>NB: getYear() and setYear() are omitted by design.</p>
