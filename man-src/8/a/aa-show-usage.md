---
title: "aa-show-usage(8)"
name: "aa-show-usage"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-show-usage/"
description: "aa-show-usage – Check which profiles are used"
---

<p>aa-show-usage – Check which profiles are used</p> <h2>SYNOPSIS</h2>
<pre><code>aa-show-usage [option]</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-show-usage</b> will display data on the usage of the profiles of the system</p> <h2>OPTIONS</h2>
<p><b>aa-show-usage</b> accepts the following arguments:</p>
<dl> 
<dt>-s, --show-type {all,used,unused}</dt> 
<dd>Type of profiles to show</dd> 
<dt>-j, --json</dt> 
<dd>Output in JSON</dd> 
<dt>-d, --dir</dt> 
<dd>Path to profiles</dd> 
<dt>--show-matching-path</dt> 
<dd>Show the path of a file matching the profile. Only the first matching path of an executable is shown (not the whole list).</dd>
</dl> <h2>FILTERING OPTIONS</h2>
<p><b>aa-show-usage</b> accepts the following filters to reduce the output of information to only those entries that will match the filter. Filters use Python's regular expression syntax.</p>
<dl> 
<dt>--filter.flags FLAGS</dt> 
<dd>Filter by flags</dd> 
<dt>--filter.profile_name PROFILE_NAME</dt> 
<dd>Filter by profile name</dd> 
<dt>--filter.profile_attach PROFILE_ATTACH</dt> 
<dd>Filter by profile attachment (i.e. by path of the executable to which this profile applies)</dd> 
<dt>--filter.profile_path PROFILE_PATH</dt> 
<dd>Filter by profile path</dd>
</dl> <h2>EXAMPLES</h2>
<p>Show both the list of used and unused profiles in your system.</p>

<pre>  $ aa-show-usage
</pre>
<p>Show the list of unconfined profiles currently used by your system.</p>

<pre>  $ aa-show-usage --show-type=used --filter.flags=unconfined
</pre> <h2>BUGS</h2>
<p><b>aa-show-usage</b> needs to be able to read profiles to tell whether they are used in practice.</p>
<p><b>aa-show-usage</b> will only report directly used profiles. Profiles used via profile transitions, systemd's <b>AppArmorProfile=</b>, or API call such as <b>aa-exec</b> are not shown as used.</p>
<p>If you find any additional bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7)</p>
