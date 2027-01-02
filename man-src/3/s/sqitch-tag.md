---
title: "sqitch-tag(3)"
name: "sqitch-tag"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-tag/"
description: "sqitch-tag – Create or list tag objects"
---

<p>sqitch-tag - Create or list tag objects</p> <h2>Synopsis</h2>
<pre><code>  sqitch tag [options]
  sqitch tag &lt;name&gt;
  sqitch tag &lt;name&gt; change --note &lt;note&gt;
  sqitch tag --tag &lt;name&gt; --change &lt;change&gt;
  sqitch tag &lt;name&gt; --all</code></pre><h2>Description</h2>
<p>Tags a change or outputs a list of existing tags in one or more project plans. Tagging is useful for preparing for a release. Tags are also required in order to rework a change.</p>
<p>To specify a change, use a change specification as documented in sqitchchanges. If called with a tag name but no change, the most recent change in each plan will be tagged. If called with no name specified, a list of the current tags will be output.</p>
<p>Note that the name of the new tag must adhere to the rules as defined in sqitchchanges.</p>
<p>By default, the &quot;tag&quot; command will add a new tag to the project's default plan, as defined by the core configuration and command-line options. Pass the &quot;--all&quot; option to have it iterate over all known targets and list tags or add a tag to all the plans. This works well to keep tags in sync in all plan files.</p>
<p>To specify which plans to tag, pass the target, engine, or plan file names to tag as arguments. Use &quot;--tag&quot; and &quot;--change&quot; to disambiguate the tag and change names from the other parameters if necessary (or preferable). See &quot;Examples&quot; for examples.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--tag&quot;</dt> 
 
<dt>&quot;--tag-name&quot;</dt> 
<dd>The name of the tag to add. The name can be specified with or without this option, but the option can be useful for disambiguating the tag name from other arguments.</dd> 
<dt>&quot;-c&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
 
<dt>&quot;--change-name&quot;</dt> 
<dd>The name of the change to tag. The name can be specified with or without this option, but the option can be useful for disambiguating the change name from other arguments.</dd> 
<dt>&quot;-a&quot;</dt> 
 
<dt>&quot;--all&quot;</dt> 
<dd>List the tags or add the new tag to all the plans in a project. Cannot be mixed with target, engine, or plan file name arguments; doing so will result in an error. Useful for multi-plan projects in which tags should be kept in sync. Overrides the value of the &quot;tag.all&quot; configuration; use &quot;--no-all&quot; to override a true &quot;tag.all&quot; configuration.</dd> 
<dt>&quot;-n&quot;</dt> 
 
<dt>&quot;--note&quot;</dt> 
<dd>A brief note describing the tag. The note will be attached to the tag as a comment. Multiple invocations will be concatenated together as separate paragraphs. <p>For you Git folks out there, &quot;-m&quot; also works.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;tag.all&quot;</dt> 
<dd>List the tags or add the new tag to all the plans in a project. Useful for multi-plan projects in which tags should be kept in sync. May be overridden by &quot;--all&quot;, &quot;--no-all&quot;, or target, engine, and plan file name arguments.</dd>
</dl> <h2>Examples</h2>
<p>Get a list of tags in the default project plan:</p>

<pre>  sqitch tag
</pre>
<p>Get a list of all tags in the project:</p>

<pre>  sqitch tag --all
</pre>
<p>Get a list of the tags in the plan used by the &quot;pg&quot; engine:</p>

<pre>  sqitch tag pg
</pre>
<p>Get a list of the tags in two specific plans:</p>

<pre>  sqitch tag sqlite.plan pg.plan
</pre>
<p>Tag the latest change in the default project plan and be prompted for a note.</p>

<pre>  sqitch tag alpha1
</pre>
<p>Tag the latest change in all project plans and be prompted for a note.</p>

<pre>  sqitch tag alpha1 --all
</pre>
<p>Tag the latest change in the default project plan and and specify the note.</p>

<pre>  sqitch tag alpha2 -n 'Tag @alpha2.'
</pre>
<p>Tag change &quot;users&quot; in the default plan:</p>

<pre>  sqitch tag --tag alpha3 --change users
</pre>
<p>Tag the latest change change in the project plan used by the &quot;vertica&quot; engine:</p>

<pre>  sqitch tag --tag beta1 vertica -n 'Tag the Vertica with @beta1.'
</pre>
<p>Tag the latest change in two plans in a project:</p>

<pre>  sqitch tag -t v1.0.1 sqlite.plan pg.plan -n 'Tag @v1.0.1.'
</pre> <h2>Configuration Variables</h2>
<p>None currently.</p> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
