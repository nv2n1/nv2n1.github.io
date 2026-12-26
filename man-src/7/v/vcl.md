---
title: "vcl(7)"
name: "vcl"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vcl/"
description: "VCL – Varnish Configuration Language"
---

<p>VCL - Varnish Configuration Language</p> <h2>DESCRIPTION</h2>
<p>The VCL language is a small domain-specific language designed to be used to describe request handling and document caching policies for Varnish Cache.</p>
<p>When a new configuration is loaded, the varnishd management process translates the VCL code to C and compiles it to a shared object which is then loaded into the server process.</p>
<p>This document focuses on the syntax of the VCL language. For a full description of syntax and semantics, with ample examples, please see the online documentation at &lt;https://www.varnish-cache.org/docs/&gt; .</p>
<p>Starting with Varnish 4.0, each VCL file must start by declaring its version with <b>vcl</b> <i>&lt;major&gt;.&lt;minor&gt;</i><b>;</b> marker at the top of the file. See more about this under Versioning below.</p> <h3>Identifiers</h3>
<p>VCL language elements are generally written in ASCII.</p>
<p>Identifiers start with an ASCII alphabetic character and continue with any combination of alphabetic or numerical character, <b>-</b> or <b>_</b>.</p>
<p>To illustrate, <b>e1xam_p-le</b> is a valid identifier, <b>1try</b> and <b>a%remainder</b> are not.</p> <h3>Character Sets</h3>
<p>While identifiers can only consist of this subset of ASCII, <b>strings</b> can contain any bytes except <i>NUL</i> (zero, 0), which marks the end of the string. The Varnish Configuration Language itself is not concerned with the character encoding of strings. VCL code handling strings in different character sets needs to track encodings itself. VMODs &lt;https://varnish-cache.org/docs/trunk/reference/vmod.html&gt; exist to help with such tasks (e.g. <b>iconv</b>).</p>
<p>To illustrate, <b>&quot;🥬&quot;</b> is a valid <b>string</b> which, when interpreted as UTF-8, happens to represent code point <b>U+1F96C</b> (Leafy Green) but <b>🥬</b> is not a valid <i>identifier</i>.</p> <h3>Character Sets in HTTP</h3>
<p>Not all valid strings in VCL are valid in HTTP elements other than the body (e.g. URLs and headers). For example, HTTP header field values can not contain control characters, see also the <b>validate_headers</b> <i>ref_param_feature</i>.</p> <h3>Operators</h3>
<p>The following operators are available in VCL:</p> <dl> 
<dt><b><b>=</b></b></dt> 
<dd>Assignment operator.</dd> 
<dt><b><b>+</b>, <b>-</b>, <b>*</b>, <b>/</b>, <b>%</b></b></dt> 
<dd>Basic math on numerical values.</dd> 
<dt><b><b>+=</b>, <b>-=</b>, <b>*=</b>, <b>/=</b></b></dt> 
<dd>Assign and increment/decrement/multiply/divide operator. <p>For strings, <b>+=</b> appends.</p> </dd> 
<dt><b><b>(</b>, <b>)</b></b></dt> 
<dd>Evaluate separately.</dd> 
<dt><b><b>==</b>, <b>!=</b>, <b>&lt;</b>, <b>&gt;</b>, <b>&lt;=</b>, <b>&gt;=</b></b></dt> 
<dd>Comparisons</dd> 
<dt><b><b>~</b>, <b>!~</b></b></dt> 
<dd>Match / non-match. Can either be used with regular expressions or ACLs.</dd> 
<dt><b><b>!</b></b></dt> 
<dd>Negation.</dd> 
<dt><b><b>&amp;&amp;</b> / <b>||</b></b></dt> 
<dd>Logical and/or.</dd>
</dl>
<h3>Conditionals</h3>
<p>VCL has <b>if</b> and <b>else</b> statements. Nested logic can be implemented with the <b>elseif</b> statement (<b>elsif</b>/<b>elif</b>/<b>else if</b> are equivalent).</p>
<p>Note that there are no loops or iterators of any kind in VCL.</p> <h3>Variables</h3>
<p>VCL does most of the work by examining, <b>set</b>'ing and <b>unset</b>'ing variables:</p> 
<pre>if (req.url == &quot;/mistyped_url.html&quot;) {
    set req.url = &quot;/correct_url.html&quot;;
    unset req.http.cookie;
}
</pre>
<p>There are obvious limitations to what can be done, for instance it makes no sense to <b>unset req.url;</b> - a request must have some kind of URL to be valid, and likewise trying to manipulate a backend response when there is none (yet) makes no sense. The VCL compiler will detect such errors.</p>
<p>Variables have types. Most of them a STRINGS, and anything in VCL can be turned into a STRING, but some variables have types like <b>DURATION</b>, <b>IP</b> etc.</p>
<p>When setting a such variables, the right hand side of the equal sign must have the correct variables type, you cannot assign a STRING to a variable of type NUMBER, even if the string is <b>&quot;42&quot;</b>.</p>
<p>Explicit conversion functions are available in <i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i>.</p>
<p>For the complete album of VCL variables see: <i>vcl-var(7)</i>.</p> <h3>Strings</h3>
<p>Basic strings are enclosed in double quotes <b>&quot;</b><i>...</i><b>&quot;</b>, and may not contain newlines. Long strings are enclosed in <b>{&quot;</b><i>...</i><b>&quot;}</b> or <b>&quot;&quot;&quot;</b><i>...</i><b>&quot;&quot;&quot;</b>. They may contain any character including single double quotes <b>&quot;</b>, newline and other control characters except for the <i>NUL</i> (0x00) character.</p> <h3>Booleans</h3>
<p>Booleans can be either <b>true</b> or <b>false</b>. In addition, in a boolean context some data types will evaluate to <b>true</b> or <b>false</b> depending on their value.</p>
<p>String types will evaluate to <b>false</b> if they are unset. This allows checks of the type <b>if (req.http.opthdr) {}</b> to test if a header exists, even if it is empty, whereas <b>if (req.http.opthdr == &quot;&quot;) {}</b> does not distinguish if the header does not exist or if it is empty.</p>
<p>Backend types will evaluate to <b>false</b> if they don't have a backend assigned; integer types will evaluate to <b>false</b> if their value is zero; duration types will evaluate to <b>false</b> if their value is equal or less than zero.</p> <h3>Time</h3>
<p>VCL has time. A duration can be added to a time to make another time. In string context they return a formatted string in RFC1123 format, e.g. <b>Sun, 06 Nov 1994 08:49:37 GMT</b>.</p>
<p>The keyword <b>now</b> returns a notion of the current time, which is kept consistent during VCL subroutine invocations, so during the execution of a VCL state subroutine (<b>vcl_* {}</b>), including all user-defined subroutines being called, <b>now</b> always returns the same value.</p> <h3>Durations</h3>
<p>Durations are defined by a number followed by a unit. The number can include a fractional part, e.g. <b>1.5s</b>. The supported units are:</p> <dl> 
<dt><b><b>ms</b></b></dt> 
<dd>milliseconds</dd> 
<dt><b><b>s</b></b></dt> 
<dd>seconds</dd> 
<dt><b><b>m</b></b></dt> 
<dd>minutes</dd> 
<dt><b><b>h</b></b></dt> 
<dd>hours</dd> 
<dt><b><b>d</b></b></dt> 
<dd>days</dd> 
<dt><b><b>w</b></b></dt> 
<dd>weeks</dd> 
<dt><b><b>y</b></b></dt> 
<dd>years</dd>
</dl>
<p>In string context they return a string with their value rounded to 3 decimal places and excluding the unit, e.g. <b>1.500</b>.</p> <h3>Integers</h3>
<p>Certain fields are integers, used as expected. In string context they return a string, e.g. <b>1234</b>.</p> <h3>Real numbers</h3>
<p>VCL understands real numbers. In string context they return a string with their value rounded to 3 decimal places, e.g. <b>3.142</b>.</p> <h3>Regular Expressions</h3>
<p>Varnish uses Perl-compatible regular expressions (PCRE). For a complete description please see the <a href="/docs/linux/man/3-pcre/">pcre</a>(3) man page.</p>
<p>To send flags to the PCRE engine, such as to do case-insensitive matching, add the flag within parens following a question mark, like this:</p> 
<pre># If host is NOT example dot com..
if (req.http.host !~ &quot;(?i)example\.com$&quot;) {
    ...
}
</pre>
<h3>Include statement</h3>
<p>To include a VCL file in another file use the <b>include</b> keyword:</p> 
<pre>include &quot;foo.vcl&quot;;
</pre>
<p>The included file can be specified as follows:</p> <ul> <li>If the path starts with '/', it is an absolute path.</li> <li>If the path starts with './', it is relative to the including VCL file.</li> <li>Otherwise, it is a relative path searched in one of the <b>vcl_path</b> directories.</li>
</ul><p>Optionally, the <b>include</b> keyword can take a <b>+glob</b> flag to include all files matching a glob pattern:</p> 
<pre>include +glob &quot;/etc/varnish/example.org/*.vcl&quot;;
</pre>
<p>Note that the <b>+glob</b> option can only be used with absolute paths and relative paths starting with './', which means that <b>+glob</b> includes cannot be searched in <b>vcl_path</b> directories.</p> <h3>Import statement</h3>
<p>The <b>import</b> statement is used to load Varnish Modules (VMODs.)</p>
<p>Example:</p> 
<pre>import std;
sub vcl_recv {
    std.log(&quot;foo&quot;);
}
</pre>
<h3>Comments</h3>
<p>Single lines of VCL can be commented out using <b>//</b> or <b>#</b>. Multi-line blocks can be commented out with <b>/*</b><i>block</i><b>*/</b>.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    // Single line of out-commented VCL.
    # Another way of commenting out a single line.
    /*
        Multi-line block of commented-out VCL.
    */
}
</pre>
<h3>Backends and health probes</h3>
<p>Please see <i>vcl-backend(7)</i> and <i>vcl-probe(7)</i></p> <h3>Access Control List (ACL)</h3>
<p>An Access Control List (ACL) declaration creates and initialises a named access control list which can later be used to match client addresses:</p> 
<pre>acl localnetwork {
    &quot;localhost&quot;;    # myself
    &quot;192.0.2.0&quot;/24; # and everyone on the local network
    ! &quot;192.0.2.23&quot;; # except for the dial-in router
}
</pre>
<p>If an ACL entry specifies a host name which Varnish is unable to resolve, it will match any address it is compared to. Consequently, if it is preceded by a negation mark, it will reject any address it is compared to, which may not be what you intended. If the entry is enclosed in parentheses, however, it will simply be ignored if the host name cannot be resolved.</p>
<p>To match an IP address against an ACL, simply use the match operator:</p> 
<pre>if (client.ip ~ localnetwork) {
    return (pipe);
}
</pre>
<p>ACLs have feature flags which can be set or cleared for each ACL individually:</p> <ul> <li><i>+log</i> - Emit a <i>Acl</i> record in VSL to tell if a match was found or not.</li> <li><i>+table</i> - Implement the ACL with a table instead of compiled code. This runs a little bit slower, but compiles large ACLs much faster.</li> <li><i>-pedantic</i> - Allow masks to cover non-zero host-bits. This allows the following to work:</li>
</ul> 
<pre>acl foo -pedantic +log {
    &quot;firewall.example.com&quot; / 24;
}
</pre>
<p>However, if the name resolves to both IPv4 and IPv6 you will still get an error.</p>
<dl> 
<dt>•</dt> 
<dd><i>+fold</i> - Fold ACL supernets and adjacent networks. <p>With this parameter set to on, ACLs are optimized in that subnets contained in other entries are skipped (e.g. if 1.2.3.0/24 is part of the ACL, an entry for 1.2.3.128/25 will not be added) and adjacent entries get folded (e.g. if both 1.2.3.0/25 and 1.2.3.128/25 are added, they will be folded to 1.2.3.0/24).</p> <p>Skip and fold operations on VCL entries are output as warnings during VCL compilation as entries from the VCL are processed in order.</p> <p>Logging under the <b>VCL_acl</b> tag can change with this parameter enabled: Matches on skipped subnet entries are now logged as matches on the respective supernet entry. Matches on folded entries are logged with a shorter netmask which might not be contained in the original ACL as defined in VCL. Such log entries are marked by <b>fixed: folded</b>.</p> <p>Negated ACL entries are never folded.</p> </dd>
</dl><h3>VCL objects</h3>
<p>A VCL object can be instantiated with the <b>new</b> keyword:</p> 
<pre>sub vcl_init {
    new b = directors.round_robin();
    b.add_backend(node1);
}
</pre>
<p>The object name (<b>b</b> in the example) needs to be a valid <i>Identifier</i> <i>&lt;Identifiers&gt;</i>.</p>
<p>This is only available in <b>vcl_init</b>.</p> <h3>Subroutines</h3>
<p>A subroutine is used to group code for legibility or reusability:</p> 
<pre>sub pipe_if_local {
    if (client.ip ~ localnetwork) {
        return (pipe);
    }
}
</pre>
<p>Subroutines in VCL do not take arguments, nor do they return values. The built in subroutines all have names beginning with <b>vcl_</b>, which is reserved.</p>
<p>To call a subroutine, use the <b>call</b> keyword followed by the subroutine's name:</p> 
<pre>sub vcl_recv {
    call pipe_if_local;
}
</pre>
<h3>Return statements</h3>
<p>The ongoing <b>vcl_*</b> subroutine execution ends when a <b>return(</b><i>&lt;action&gt;</i><b>)</b> statement is made.</p>
<p>The <i>&lt;action&gt;</i> specifies how execution should proceed. The context defines which actions are available.</p>
<p>It is possible to exit a subroutine that is not part of the built-in ones using a simple <b>return</b> statement without specifying an action. It exits the subroutine without transitioning to a different state:</p> 
<pre>sub filter_cookies {
    if (!req.http.cookie) {
        return;
    }
    # complex cookie filtering
}
</pre>
<h3>Multiple subroutines</h3>
<p>If multiple subroutines with the name of one of the built-in ones are defined, they are concatenated in the order in which they appear in the source.</p>
<p>The built-in VCL distributed with Varnish will be implicitly concatenated when the VCL is compiled.</p> <h3>Functions</h3>
<p>The following built-in functions are available:</p> <h3>ban(STRING)</h3> <p>Deprecated. See <i>std.ban()</i>.</p><p>The <b>ban()</b> function is identical to <i>std.ban()</i>, but does not provide error reporting.</p>
<h3>hash_data(input)</h3> <p>Adds an input to the hash input. In the built-in VCL <b>hash_data()</b> is called on the host and URL of the request. Available in <b>vcl_hash</b>.</p><h3>synthetic(STRING)</h3> <p>Prepare a synthetic response body containing the <i>STRING</i>. Available in <b>vcl_synth</b> and <b>vcl_backend_error</b>.</p><p>Identical to <b>set resp.body</b> / <b>set beresp.body</b>.</p>
<h3>regsub(str, regex, sub)</h3> <p>Returns a copy of <i>str</i> with the first occurrence of the regular expression <i>regex</i> replaced with <i>sub</i>. Within <i>sub</i>, <b>\0</b> (which can also be spelled <b>\&amp;</b>) is replaced with the entire matched string, and <b>\</b><i>n</i> is replaced with the contents of subgroup <i>n</i> in the matched string.</p><h3>regsuball(str, regex, sub)</h3> <p>As <b>regsub()</b>, but this replaces all occurrences.</p><p>For converting or casting VCL values between data types use the functions available in the std VMOD.</p> <h2>Versioning</h2>
<p>Multiple versions of the VCL syntax can coexist within certain constraints.</p>
<p>The VCL syntax version at the start of VCL file specified with <b>-f</b> sets the hard limit that cannot be exceeded anywhere, and it selects the appropriate version of the builtin VCL.</p>
<p>That means that you can never include <b>vcl 9.1;</b> from <b>vcl 8.7;</b>, but the opposite <i>may</i> be possible, to the extent the compiler supports it.</p>
<p>Files pulled in via <b>include</b> do not need to have a <b>vcl</b> <i>X.Y</i><b>;</b> but it may be a good idea to do it anyway, to not have surprises in the future. The syntax version set in an included file only applies to that file and any files it includes - unless these set their own VCL syntax version.</p>
<p>The version of Varnish this file belongs to supports syntax 4.0 and 4.1.</p> <h2>EXAMPLES</h2>
<p>For examples, please see the online documentation.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i>vcl-backend(7)</i></li> <li><i>vcl-probe(7)</i></li> <li><i>vcl-step(7)</i></li> <li><i>vcl-var(7)</i></li> <li><i><a href="/docs/linux/man/3-vmod_directors/">vmod_directors</a>(3)</i></li> <li><i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i></li>
</ul><h2>HISTORY</h2>
<p>VCL was developed by Poul-Henning Kamp in cooperation with Verdens Gang AS, Redpill Linpro and Varnish Software. This manual page is written by Per Buer, Poul-Henning Kamp, Martin Blix Grydeland, Kristian Lyngstøl, Lasse Karstensen and others.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same license as Varnish itself. See LICENSE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2015 Varnish Software AS</li>
</ul>
