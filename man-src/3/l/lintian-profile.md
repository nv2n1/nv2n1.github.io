---
title: "Lintian::Profile(3)"
name: "lintian-profile"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-profile/"
description: "Lintian::Profile – Profile parser for Lintian"
---

<p>Lintian::Profile – Profile parser for Lintian</p> <h2>SYNOPSIS</h2>
<pre><code> my $profile = Lintian::Profile-&gt;new ('debian');</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Profile handles finding, parsing and implementation of Lintian Profiles as well as loading the relevant Lintian checks.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>$prof-&gt;<b>known_aliases()</b></dt> 
<dd>Returns a hash with old names that have new names.</dd> 
<dt>$prof-&gt;profile_list</dt> 
<dd>Returns a list ref of the (normalized) names of the profile and its parents. The first element of the list is the name of the profile itself, the second is its parent and so on. <p>Note: This list is a reference. The contents should not be modified.</p> </dd> 
<dt>our_vendor</dt> 
 
<dt>$prof-&gt;name</dt> 
<dd>Returns the name of the profile, which may differ from the name used to create this instance of the profile (e.g. due to symlinks).</dd> 
<dt>load ([$profname[, $ipath[, $extra]]])</dt> 
<dd>Loads a new profile. $profname is the name of the profile and $ipath is a list reference containing the path to one (or more) Lintian &quot;roots&quot;. <p>If $profname is &quot;undef&quot;, the default vendor will be loaded based on Dpkg::Vendor::get_current_vendor.</p> <p>If $ipath is not given, a default one will be used.</p> </dd> 
<dt>$prof-&gt;known_tags</dt> 
 
<dt>$prof-&gt;enabled_tags</dt> 
 
<dt>$prof-&gt;get_tag ($name)</dt> 
<dd>Returns the Lintian::Tag for $tag if known. Otherwise it returns undef.</dd> 
<dt>get_current_name</dt> 
 
<dt>set_durable ($tag)</dt> 
 
<dt>$prof-&gt;is_durable ($tag)</dt> 
<dd>Returns a false value if the tag has been marked as &quot;non-overridable&quot;. Otherwise it returns a truth value.</dd> 
<dt>$prof-&gt;known_checks</dt> 
 
<dt>$prof-&gt;enabled_checks</dt> 
 
<dt>$prof-&gt;enable_tag ($name)</dt> 
<dd>Enables a tag.</dd> 
<dt>$prof-&gt;disable_tag ($name)</dt> 
<dd>Disable a tag.</dd> 
<dt>read_profile</dt> 
 
<dt>display_level_for_tag</dt> 
 
<dt>tag_is_enabled(TAG)</dt> 
 
<dt>display(OPERATION, RELATION, VISIBILITY)</dt> 
<dd>Configure which tags are displayed by visibility. OPERATION is &quot;+&quot; to display the indicated tags, &quot;-&quot; to not display the indicated tags, or &quot;=&quot; to not display any tags except the indicated ones. RELATION is one of &quot;&lt;&quot;, &quot;&lt;=&quot;, &quot;=&quot;, &quot;&gt;=&quot;, or &quot;&gt;&quot;. The OPERATION will be applied to all values of visibility that match the given RELATION on the VISIBILITY argument. If either of those arguments are undefined, the action applies to any value for that variable. For example:  <pre>    $tags-&gt;display('=', '&gt;=', 'error');
    </pre> <p>turns off display of all tags and then enables display of any tag of visibility error or higher.</p>  <pre>    $tags-&gt;display('+', '&gt;', 'warning');
    </pre> <p>adds to the current configuration display of all tags with a visibility higher than warning.</p>  <pre>    $tags-&gt;display('-', '=', 'info');
    </pre> <p>turns off display of tags of visibility info.</p> <p>This method throws an exception on errors, such as an unknown visibility or an impossible constraint (like &quot;&gt; serious&quot;).</p> </dd> 
<dt>search_space</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Niels Thykier &lt;niels@thykier.net&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
