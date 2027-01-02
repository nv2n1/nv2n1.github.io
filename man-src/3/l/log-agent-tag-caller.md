---
title: "Log::Agent::Tag::Caller(3)"
name: "log-agent-tag-caller"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-tag-caller/"
description: "Log::Agent::Tag::Caller – formats caller information"
---

<p>Log::Agent::Tag::Caller – formats caller information</p> <h2>SYNOPSIS</h2>
<pre><code> Not intended to be used directly
 Inherits from Log::Agent::Tag.</code></pre><h2>DESCRIPTION</h2>
<p>This class handles caller information for Log::Agent services and is not meant to be used directly.</p>
<p>This manpage therefore only documents the creation routine parameters that can be specified at the Log::Agent level via the &quot;-caller&quot; switch in the <b>logconfig()</b> routine.</p> <h2>CALLER INFORMATION ENTITIES</h2>
<p>This class knows about four entities: <i>package</i>, <i>filename</i>, <i>line</i> and <i>subroutine</i>, which are to be understood within the context of the Log::Agent routine being called (e.g. a <b>logwarn()</b> routine), namely:</p>
<dl> 
<dt>package</dt> 
<dd>This is the package name where the call to the <b>logwarn()</b> routine was made. It can be specified as &quot;pack&quot; for short, or spelled out completely.</dd> 
<dt>filename</dt> 
<dd>This is the file where the call to the <b>logwarn()</b> routine was made. It can be specified as &quot;file&quot; for short, or spelled out completely.</dd> 
<dt>line</dt> 
<dd>This is the line number where the call to the <b>logwarn()</b> routine was made, in file <i>filename</i>. The name is short enough to be spelled out completely.</dd> 
<dt>subroutine</dt> 
<dd>This is the subroutine where the call to the <b>logwarn()</b> routine was made. If the call is made outside a subroutine, this will be empty. The name is long enough to warrant the &quot;sub&quot; abbreviation if you don't wish to spell it out fully.</dd>
</dl> <h2>CREATION ROUTINE PARAMETERS</h2>
<p>The purpose of those parameters is to define how caller information entities (as defined by the previous section) will be formatted within the log message.</p>
<dl> 
<dt>&quot;-display&quot; =&gt; <i>string</i></dt> 
<dd>Specifies a string with minimal variable substitution: only the caller information entities specified above, or their abbreviation, will be interpolated. For instance:  <pre>    -display =&gt; '($package::$sub/$line)'
    </pre> <p>Don't forget to use simple quotes to avoid having Perl interpolate those as variables, or escape their leading &quot;$&quot; sign otherwise. Using this convention was deemed to more readable (and natural in Perl) than SGML entities such as &quot;&amp;pack;&quot;.</p> <p>Using this switch supersedes the &quot;-info&quot; and &quot;-format&quot; switches.</p> </dd> 
<dt>&quot;-format&quot; =&gt; <i>printf format</i></dt> 
<dd>Formatting instructions for the caller information entities listed by the &quot;-info&quot; switch. For instance:  <pre>    -format =&gt; &quot;%s:%4d&quot;
    </pre> <p>if you have specified two entities in &quot;-info&quot;.</p> <p>The special formatting macro %a stands for all the entities specified by &quot;-info&quot; and is rendered by a string where values are separated by &quot;:&quot;.</p> </dd> 
<dt>&quot;-info&quot; =&gt; <i>&quot;space separated list of parameters&quot;</i></dt> 
<dd>Specifies a list of caller information entities that are to be formatted using the &quot;-format&quot; specification. For instance:  <pre>    -info =&gt; &quot;pack sub line&quot;
    </pre> <p>would only report those three entities.</p> </dd> 
<dt>&quot;-postfix&quot; =&gt; <i>flag</i></dt> 
<dd>Whether the string resulting from the formatting of the caller information entities should be appended to the regular log message or not (i.e. prepended, which is the default).</dd> 
<dt>&quot;-separator&quot; =&gt; <i>string</i></dt> 
<dd>The separation string between the tag and the log message. A single space by default.</dd>
</dl> <h2>AUTHORS</h2>
<p>Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt; created the module, it is currently maintained by Mark Rogaski &lt;mrogaski@cpan.org&gt;.</p>
<p>Thanks to Jeff Boes for uncovering wackiness in <b>caller()</b>.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1999 Raphael Manfredi. Copyright (C) 2002 Mark Rogaski; all rights reserved.</p>
<p>See <b>Log::Agent</b>(3) or the README file included with the distribution for license information.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3), <b>Log::Agent::Message</b>(3).</p>
