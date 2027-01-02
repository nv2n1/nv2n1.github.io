---
title: "CGI::FormBuilder::Util(3)"
name: "cgi-formbuilder-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-util/"
description: "CGI::FormBuilder::Util – Utility functions for FormBuilder"
---

<p>CGI::FormBuilder::Util – Utility functions for FormBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::FormBuilder::Util;
    belch "Badness";
    puke "Egads";
    debug 2, "Debug message for level 2";</code></pre><h2>DESCRIPTION</h2>
<p>This module exports some common utility functions for <b>FormBuilder</b>. These functions are intended for internal use, however I must admit that, from time to time, I just import this module and use some of the routines directly (like htmltag() to generate HTML).</p> <h2>USEFUL FUNCTIONS</h2>
<p>These can be used directly and are somewhat useful. Don't tell anyone I said that, though.</p> <h3>debug($level, $string)</h3>
<p>This prints out the given string only if $DEBUG is greater than the $level specified. For example:</p>

<pre>    $CGI::FormBuilder::Util::DEBUG = 1;
    debug 1, &quot;this is printed&quot;;
    debug 2, &quot;but not this one&quot;;
</pre>
<p>A newline is automatically included, so don't provide one of your own.</p> <h3>belch($string)</h3>
<p>A modified &quot;warn&quot; that prints out a better message with a newline added.</p> <h3>puke($string)</h3>
<p>A modified &quot;die&quot; that prints out a useful message.</p> <h3>escapeurl($string)</h3>
<p>Returns a properly escaped string suitable for including in URL params.</p> <h3>escapehtml($string)</h3>
<p>Returns an HTML-escaped string suitable for embedding in HTML tags.</p> <h3>escapejs($string)</h3>
<p>Returns a string suitable for including in JavaScript. Minimal processing.</p> <h3>htmltag($name, %attr)</h3>
<p>This generates an XHTML-compliant tag for the name $name based on the %attr specified. For example:</p>

<pre>    my $table = htmltag('table', cellpadding =&gt; 1, border =&gt; 0);
</pre>
<p>No routines are provided to close tags; you must manually print a closing &quot;&lt;/table&gt;&quot; tag.</p> <h3>htmlattr($name, %attr)</h3>
<p>This cleans any internal <b>FormBuilder</b> attributes from the specified tag. It is automatically called by htmltag().</p> <h3>toname($string)</h3>
<p>This is responsible for the auto-naming functionality of <b>FormBuilder</b>. Since you know Perl, it's easiest to just show what it does:</p>

<pre>    $name =~ s!\.\w+$!!;                # lose trailing &quot;.suf&quot;
    $name =~ s![^a-zA-Z0-9.-/]+! !g;    # strip non-alpha chars
    $name =~ s!\b(\w)!\u$1!g;           # convert _ to space/upper
</pre>
<p>This results in something like &quot;cgi_script.pl&quot; becoming &quot;Cgi Script&quot;.</p> <h3>tovar($string)</h3>
<p>Turns a string into a variable name. Basically just strips &quot;\W&quot;, and prefixes &quot;fb_&quot; on the front of it.</p> <h3>ismember($el, @array)</h3>
<p>Returns true if $el is in @array</p> <h2>USELESS FUNCTIONS</h2>
<p>These are totally useless outside of <b>FormBuilder</b> internals.</p> <h3>autodata($ref)</h3>
<p>This dereferences $ref and returns the underlying data. For example:</p>

<pre>    %hash  = autodata($hashref);
    @array = autodata($arrayref);
</pre> <h3>arghash(@_)</h3>
<p>This returns a hash of options passed into a sub:</p>

<pre>    sub field {
        my $self = shift;
        my %opt  = arghash(@_);
    }
</pre>
<p>It will return a hashref in scalar context.</p> <h3>arglist(@_)</h3>
<p>This returns a list of args passed into a sub:</p>

<pre>    sub value {
        my $self = shift;
        $self-&gt;{value} = arglist(@_);
</pre>
<p>It will return an arrayref in scalar context.</p> <h3>indent($num)</h3>
<p>A simple sub that returns 4 spaces x $num. Used to indent code.</p> <h3>optalign(\@opt)</h3>
<p>This returns the options specified as an array of arrayrefs, which is what <b>FormBuilder</b> expects internally.</p> <h3>optsort($sortref, @opt)</h3>
<p>This sorts and returns the options based on $sortref. It expects @opt to be in the format returned by optalign(). The $sortref spec can be the string &quot;NAME&quot;, &quot;NUM&quot;, or a reference to a &amp;sub which takes pairs of values to compare.</p> <h3>optval($opt)</h3>
<p>This takes one of the elements of @opt and returns it split up. Useless outside of <b>FormBuilder</b>.</p> <h3>rearrange($ref, $name)</h3>
<p>Rearranges arguments designed to be per-field from the global inheritor.</p> <h3>basename</h3>
<p>Returns the script name or $0 hacked up to the first dir</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder</p> <h2>REVISION</h2>
<p>$Id: Util.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
