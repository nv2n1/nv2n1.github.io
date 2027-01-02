---
title: "App::Sqitch::Plan::Change(3)"
name: "app-sqitch-plan-change"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-change/"
description: "App::Sqitch::Plan::Change – Sqitch deployment plan tag"
---

<p>App::Sqitch::Plan::Change - Sqitch deployment plan tag</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
  for my $line ($plan-&gt;lines) {
      say $line-&gt;as_string;
  }</code></pre><h2>Description</h2>
<p>A App::Sqitch::Plan::Change represents a change as parsed from a plan file. In addition to the interface inherited from App::Sqitch::Plan::Line, it offers interfaces for parsing dependencies from the deploy script, as well as for opening the deploy, revert, and verify scripts.</p> <h2>Interface</h2>
<p>See App::Sqitch::Plan::Line for the basics.</p> <h3>Accessors</h3>
<p><i>&quot;since_tag&quot;</i><i></i></p>
<p>An App::Sqitch::Plan::Tag object representing the last tag to appear in the plan <b>before</b> the change. May be &quot;undef&quot;.</p>
<p><i>&quot;pspace&quot;</i><i></i></p>
<p>Blank space separating the change name from the dependencies, timestamp, and planner in the file.</p>
<p><i>&quot;is_reworked&quot;</i><i></i></p>
<p>Boolean indicting whether or not the change has been reworked.</p>
<p><i>&quot;info&quot;</i><i></i></p>
<p>Information about the change, returned as a string. Includes the change ID, the name and email address of the user who added the change to the plan, and the timestamp for when the change was added to the plan.</p>
<p><i>&quot;id&quot;</i><i></i></p>
<p>A SHA1 hash of the data returned by info(), which can be used as a globally-unique identifier for the change.</p>
<p><i>&quot;timestamp&quot;</i><i></i></p>
<p>Returns the an App::Sqitch::DateTime object representing the time at which the change was added to the plan.</p>
<p><i>&quot;planner_name&quot;</i><i></i></p>
<p>Returns the name of the user who added the change to the plan.</p>
<p><i>&quot;planner_email&quot;</i><i></i></p>
<p>Returns the email address of the user who added the change to the plan.</p>
<p><i>&quot;parent&quot;</i><i></i></p>
<p>Parent change object.</p>
<p><i>&quot;tags&quot;</i><i></i></p>
<p>A list of tag objects associated with the change.</p> <h3>Instance Methods</h3>
<p><i>&quot;path_segments&quot;</i><i></i></p>

<pre>  my @segments = $change-&gt;path_segments;
</pre>
<p>Returns the path segment for the change. For example, if the change is named &quot;foo&quot;, &quot;('foo.sql')&quot; is returned. If the change is named &quot;functions/bar&gt; &quot;('functions', 'bar.sql')&quot; is returned. Internally, this data is used to create the deploy, revert, and verify file names.</p>
<p><i>&quot;deploy_dir&quot;</i><i></i></p>

<pre>  my $file = $change-&gt;deploy_dir;
</pre>
<p>Returns the path to the deploy directory for the change.</p>
<p><i>&quot;deploy_file&quot;</i><i></i></p>

<pre>  my $file = $change-&gt;deploy_file;
</pre>
<p>Returns the path to the deploy script file for the change.</p>
<p><i>&quot;revert_dir&quot;</i><i></i></p>

<pre>  my $file = $change-&gt;revert_dir;
</pre>
<p>Returns the path to the revert directory for the change.</p>
<p><i>&quot;revert_file&quot;</i><i></i></p>

<pre>  my $file = $change-&gt;revert_file;
</pre>
<p>Returns the path to the revert script file for the change.</p>
<p><i>&quot;verify_dir&quot;</i><i></i></p>

<pre>  my $file = $change-&gt;verify_dir;
</pre>
<p>Returns the path to the verify directory for the change.</p>
<p><i>&quot;verify_file&quot;</i><i></i></p>

<pre>  my $file = $change-&gt;verify_file;
</pre>
<p>Returns the path to the verify script file for the change.</p>
<p><i>&quot;script_file&quot;</i><i></i></p>

<pre>  my $file = $sqitch-&gt;script_file($script_name);
</pre>
<p>Returns the path to a script, for the change.</p>
<p><i>&quot;script_hash&quot;</i><i></i></p>

<pre>  my $hash = $change-&gt;script_hash;
</pre>
<p>Returns the hex digest of the SHA-1 hash for the deploy script.</p>
<p><i>&quot;rework_tags&quot;</i><i></i></p>

<pre>  my @tags = $change-&gt;rework_tags;
</pre>
<p>Returns a list of tags that occur between a change and its next reworking. Returns an empty list if the change is not reworked.</p>
<p><i>&quot;add_tag&quot;</i><i></i></p>

<pre>  $change-&gt;add_tag($tag);
</pre>
<p>Adds a tag object to the change.</p>
<p><i>&quot;add_rework_tags&quot;</i><i></i></p>

<pre>  $change-&gt;add_rework_tags(@tags);
</pre>
<p>Adds tags to the list of rework tags.</p>
<p><i>&quot;clear_rework_tags&quot;</i><i></i></p>

<pre>  $change-&gt;clear_rework_tags(@tags);
</pre>
<p>Clears the list of rework tags.</p>
<p><i>&quot;requires&quot;</i><i></i></p>

<pre>  my @requires = $change-&gt;requires;
</pre>
<p>Returns a list of App::Sqitch::Plan::Depend objects representing changes required by this change.</p>
<p><i>&quot;requires_changes&quot;</i><i></i></p>

<pre>  my @requires_changes = $change-&gt;requires_changes;
</pre>
<p>Returns a list of the &quot;App::Sqitch::Plan::Change&quot; objects representing changes required by this change.</p>
<p><i>&quot;conflicts&quot;</i><i></i></p>

<pre>  my @conflicts = $change-&gt;conflicts;
</pre>
<p>Returns a list of App::Sqitch::Plan::Depend objects representing changes with which this change conflicts.</p>
<p><i>&quot;conflicts_changes&quot;</i><i></i></p>

<pre>  my @conflicts_changes = $change-&gt;conflicts_changes;
</pre>
<p>Returns a list of the &quot;App::Sqitch::Plan::Change&quot; objects representing changes with which this change conflicts.</p>
<p><i>&quot;dependencies&quot;</i><i></i></p>

<pre>  my @dependencies = $change-&gt;dependencies;
</pre>
<p>Returns a list of App::Sqitch::Plan::Depend objects representing all dependencies, required and conflicting.</p>
<p><i>&quot;is_deploy&quot;</i><i></i></p>
<p>Returns true if the change is intended to be deployed, and false if it should be reverted.</p>
<p><i>&quot;is_revert&quot;</i><i></i></p>
<p>Returns true if the change is intended to be reverted, and false if it should be deployed.</p>
<p><i>&quot;action&quot;</i><i></i></p>
<p>Returns &quot;deploy&quot; if the change should be deployed, or &quot;revert&quot; if it should be reverted.</p>
<p><i>&quot;format_tag_qualified_name&quot;</i><i></i></p>

<pre>  my $tag_qualified_name = $change-&gt;format_tag_qualified_name;
</pre>
<p>Returns a string with the change name followed by the next tag in the plan. Useful for displaying unambiguous change specifications for reworked changes. If there is no tag appearing in the file after the change, the @HEAD will be used.</p>
<p><i>&quot;format_name_with_tags&quot;</i><i></i></p>

<pre>  my $name_with_tags = $change-&gt;format_name_with_tags;
</pre>
<p>Returns a string formatted with the change name followed by the list of tags, if any, associated with the change. Used to display a change as it is deployed.</p>
<p><i>&quot;format_dependencies&quot;</i><i></i></p>

<pre>  my $dependencies = $change-&gt;format_dependencies;
</pre>
<p>Returns a string containing a bracketed list of dependencies. If there are no dependencies, an empty string will be returned.</p>
<p><i>&quot;format_name_with_dependencies&quot;</i><i></i></p>

<pre>  my $name_with_dependencies = $change-&gt;format_name_with_dependencies;
</pre>
<p>Returns a string formatted with the change name followed by a bracketed list of dependencies, if any, associated with the change. Used to display a change when added to a plan.</p>
<p><i>&quot;format_op_name_dependencies&quot;</i><i></i></p>

<pre>  my $op_name_dependencies = $change-&gt;format_op_name_dependencies;
</pre>
<p>Like &quot;format_name_with_dependencies&quot;, but includes the operator, if present.</p>
<p><i>&quot;format_planner&quot;</i><i></i></p>

<pre>  my $planner = $change-&gt;format_planner;
</pre>
<p>Returns a string formatted with the name and email address of the user who added the change to the plan.</p>
<p><i>&quot;deploy_handle&quot;</i><i></i></p>

<pre>  my $fh = $change-&gt;deploy_handle;
</pre>
<p>Returns an IO::File file handle, opened for reading, for the deploy script for the change.</p>
<p><i>&quot;revert_handle&quot;</i><i></i></p>

<pre>  my $fh = $change-&gt;revert_handle;
</pre>
<p>Returns an IO::File file handle, opened for reading, for the revert script for the change.</p>
<p><i>&quot;verify_handle&quot;</i><i></i></p>

<pre>  my $fh = $change-&gt;verify_handle;
</pre>
<p>Returns an IO::File file handle, opened for reading, for the verify script for the change.</p>
<p><i>&quot;note_prompt&quot;</i><i></i></p>

<pre>  my $prompt = $change-&gt;note_prompt(
      for     =&gt; 'rework',
      scripts =&gt; [$change-&gt;deploy_file, $change-&gt;revert_file],
  );
</pre>
<p>Overrides the implementation from &quot;App::Sqitch::Plan::Line&quot; to add the &quot;files&quot; parameter. This is a list of the files to be created for the command. These will usually be the deploy, revert, and verify files, but the caller might not be creating all of them, so it needs to pass the list.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Plan</dt> 
<dd>Class representing a plan.</dd> 
<dt>App::Sqitch::Plan::Line</dt> 
<dd>Base class from which App::Sqitch::Plan::Change inherits.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
