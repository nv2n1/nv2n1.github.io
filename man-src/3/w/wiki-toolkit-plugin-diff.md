---
title: "Wiki::Toolkit::Plugin::Diff(3)"
name: "wiki-toolkit-plugin-diff"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-plugin-diff/"
description: "Wiki::Toolkit::Plugin::Diff – format differences between two Wiki::Toolkit pages"
---

<p>Wiki::Toolkit::Plugin::Diff – format differences between two Wiki::Toolkit pages</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Plugin::Diff;
  my $plugin = Wiki::Toolkit::Plugin::Diff-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $plugin );   # called before any node reads
  my %diff = $plugin-&gt;differences( node =&gt; 'Imperial College',
                                left_version =&gt; 3,
                                right_version =&gt; 5);</code></pre><h2>DESCRIPTION</h2>
<p>A plug-in for Wiki::Toolkit sites, which provides a nice extract of differences between two versions of a node.</p> <h2>BASIC USAGE</h2>
<p><b>differences</b></p>

<pre>  my %diff_vars = $plugin-&gt;differences(
      node          =&gt; &quot;Home Page&quot;,
      left_version  =&gt; 3,
      right_version =&gt; 5
  );
</pre>
<p>Takes a series of key/value pairs:</p>
<ul> <li><b>left_version</b> <p>The node version whose content we're considering canonical.</p> </li> <li><b>right_version</b> <p>The node version that we're showing the differences from.</p> </li> <li><b>meta_include</b> <p>Filter the list of metadata fields to only include a certain list in the diff output. The default is to include all metadata fields.</p> </li> <li><b>meta_exclude</b> <p>Filter the list of metadata fields to exclude certain fields from the diff output. The default is the following list, to match previous version (OpenGuides) behaviour: <br/> &quot;qw( <br/> username <br/> comment <br/> __categories__checksum <br/> __locales__checksum )&quot;</p> <p>Agreed this list is hopelessly inadequate, especially for OpenGuides. Hopefully, future wiki designers will use the meta_include parameter to specify exactly what metadata they want to appear on the diff.</p> </li>
</ul>
<p>The differences method returns a list of key/value pairs, which can be assigned to a hash:</p>
<dl> 
<dt><b>left_version</b></dt> 
<dd>The node version whose content we're considering canonical.</dd> 
<dt><b>right_version</b></dt> 
<dd>The node version that we're showing the differences from.</dd> 
<dt><b>content</b></dt> 
<dd>The (formatted) contents of the <i>Left</i> version of the node.</dd> 
<dt><b>diff</b></dt> 
<dd>An array of hashrefs of &quot;hunks&quot; of differences between the versions. It is assumed that the display will be rendered in HTML, and SPAN tags are inserted with a class of diff1 or diff2, to highlight which individual words have actually changed. Display the contents of diff using a &lt;table&gt;, with each member of the array corresponding to a row &lt;TR&gt;, and keys {left} and {right} being two columns &lt;TD&gt;. <p>Usually you will want to feed this through a templating system, such as Template Toolkit, which makes iterating the AoH very easy.</p> </dd>
</dl> <h2>ADVANCED</h2>
<p>Wiki::Toolkit::Plugin::Diff allows for a more flexible approach than HTML only rendering of pages. In particular, there are optional parameters to the constructor which control fine detail of the resultant output.</p>
<p>If this is not sufficient, the module is also subclassable, and the programmer can supply alternative methods.</p> <h3>METHODS</h3>
<p>Most of these are called internally by the plugin, but provide hooks for alternative code if the module is subclassed.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $plugin = Wiki::Toolkit::Plugin::Diff-&gt;new( option =&gt; value, option =&gt; value...);
    </pre> <p>Here, <i>option</i> can be one of the following:</p> </dd>
</dl> <dl> 
<dt><b>metadata_separator</b></dt> 
<dd>A string which is inserted between each metadata field, and also between the contents and the metadata. This defaults to &quot;&lt;br /&gt;\n&quot; so as to render each metadata field on a new line.</dd> 
<dt><b>line_number_format</b></dt> 
<dd>Used to lay out the head line number for a difference hunk. The string is eval'ed with $_ containing the line number. Default is &quot;== Line \$_ ==&quot; .</dd> 
<dt><b>word_matcher</b></dt> 
<dd>is a regular expression, used to tokenize the input string. This is the way of grouping together atomic sequences, so as to give a readable result. The default is the following:  <pre>            &amp;.+?;                   #HTML special characters e.g. &amp;lt;
            |&lt;br\s*/&gt;               #Line breaks
            |\w+\s*                 #Word with trailing spaces 
            |.                      #Any other single character
    </pre> </dd>
</dl> 
<dl> 
<dt><b>differences</b></dt> 
<dd>see above.</dd> 
<dt><b>line_number</b></dt> 
<dd>This method is called to format a line number into a suitable string. The supplied routine performs the necessary substitution of $self-&gt;{line_number_format} using eval.</dd> 
<dt><b>serialise_metadata</b></dt> 
<dd>The purpose of this method is to turn a metadata hash into a string suitable for diffing.</dd> 
<dt><b>content_escape</b></dt> 
<dd>This method is used to apply the necessary quoting or escaping of characters that could appear in the content body, that could interfere with the rendering of the diff text.</dd> 
<dt><b>intradiff</b></dt> 
<dd>This method turns an array of hunks as returned by VCS::Lite::Delta-&gt;hunks into a side by side diff listing, with highlights indicating different words and punctuation. <p>Currently, this is hardcoded to present the differences with HTML tags.</p> <p>This module is a prime candidate for migration into VCS::Lite, where this functionality really belongs.</p> </dd> 
<dt><b>get_token</b></dt> 
<dd>This allows the &quot;false positive&quot; bug discovered by Earle Martin to be solved (rt.cpan.org #6284). Effectively, the input strings (diff1 and diff2) are tokenised using the word_matcher regexp (see above), and turned into arrays of tokens. <p>The default regexp absorbs trailing whitespace, to give a more readable result. However, if a word is followed by differing whitespace or no whitespace at all, this was throwing up a diff.</p> <p>The get_token method supplied removes trailing whitespace from the key values before they are compared.</p> </dd>
</dl> <h2>TODO</h2>
<p>Move intradiff functionality into VCS::Lite.</p> <h2>BUGS AND ENHANCEMENTS</h2>
<p>Please use rt.cpan.org to report any bugs in this module. If you have any ideas for how this module could be enhanced, please email the author, or post to the Wiki::Toolkit list (cgi (hyphen) wiki (hyphen) dev (at) earth (dot) li).</p> <h2>AUTHOR</h2>
<p>I. P. Williams (ivorw_openguides [at] xemaps {dot} com) The Wiki::Toolkit team (http://www.wiki-toolkit.org/)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2004 I. P. Williams (ivorw_openguides [at] xemaps {dot} com).
     Copyright (C) 2006 the Wiki::Toolkit team (http://www.wiki-toolkit.org/)
     All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>VCS::Lite, Wiki::Toolkit, Wiki::Toolkit::Plugin, OpenGuides</p>
