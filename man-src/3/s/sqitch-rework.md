---
title: "sqitch-rework(3)"
name: "sqitch-rework"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-rework/"
description: "sqitch-rework – Rework a database change"
---

<p>sqitch-rework - Rework a database change</p> <h2>Synopsis</h2>
<pre><code>  sqitch  rework [options] [&lt;dependency-options&gt;] name</code></pre><h2>Description</h2>
<p>This command allows for the reworking of an existing database change. It is best used only under the following circumstances:</p>
<ul> <li>There are production deployments, so that you cannot revert to before the change, modify it, and then re-deploy. Just reverting, modifying, and re-deploying is the thing to do while developing the database, but once it has been released and deployed to production, you must not change previous change scripts.</li> <li>The modifications will be idempotent &lt;https://en.wikipedia.org/wiki/Idempotence&gt;. In other words, either the earlier instance of the change or the new, reworked instance can be run any number of times, and the outcome of each will be the same. They must not break each other in case one needs to deploy and revert changes.</li> <li>A tag must have been applied to the plan since the previous instance of the change. This is required so that Sqitch can disambiguate the two instances of the change. It's a good idea to always tag a release anyway. If you haven't, see sqitch-tag.</li>
</ul>
<p>If all of these hold, then feel free to rework an existing change.</p>
<p>In effect, reworking a change is similar to adding one. However, rather than writing new files for the change, the &quot;rework&quot; command copies the files for the existing change. The new files are named with the tag that comes between the changes, and serves as the file for the original change. This leaves you free to edit the existing files.</p>
<p>By default, the &quot;rework&quot; command will rework the change in the default plan and the scripts to any top directories for that plan, as defined by the core configuration and command-line options. This works well for projects in which there is a single plan with separate top directories for each engine, for example. Pass the &quot;--all&quot; option to have it iterate over all known plans and top directories (as specified for engines and targets) and rework the change to them all. Of course, the a change by that name must exist in all the plans of the reworking will fail.</p>
<p>To specify which plans to in which to rework the change, pass the target, engine, or plan file names to tag as arguments. Use &quot;--change&quot; to disambiguate the and change name from the other parameters if necessary (or preferable). See &quot;Examples&quot; for examples.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-c&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
 
<dt>&quot;--change-name&quot;</dt> 
<dd>The name of the change to rework. The name can be specified with or without this option, but the option can be useful for disambiguating the change name from other arguments.</dd> 
<dt>&quot;-r&quot;</dt> 
 
<dt>&quot;--requires&quot;</dt> 
<dd>Name of a change that is required by the new change. May be specified multiple times. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-x&quot;</dt> 
 
<dt>&quot;--conflicts&quot;</dt> 
<dd>Name of a change that conflicts with the new change. May be specified multiple times. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-a&quot;</dt> 
 
<dt>&quot;--all&quot;</dt> 
<dd>Rework the change in all plans in the project. Cannot be mixed with target, engine, or plan file name arguments; doing so will result in an error. Useful for multi-plan projects in which changes should be kept in sync. Overrides the value of the &quot;add.all&quot; configuration; use &quot;--no-all&quot; to override a true &quot;add.all&quot; configuration.</dd> 
<dt>&quot;-n&quot;</dt> 
 
<dt>&quot;--note&quot;</dt> 
<dd>A brief note describing the purpose of the reworking. The note will be attached to the change as a comment. Multiple invocations will be concatenated together as separate paragraphs. <p>For you Git folks out there, &quot;-m&quot; also works.</p> </dd> 
<dt>&quot;-e&quot;</dt> 
 
<dt>&quot;--edit&quot;</dt> 
 
<dt>&quot;--open-editor&quot;</dt> 
<dd>Open the generated change scripts in an editor.</dd> 
<dt>&quot;--no-edit&quot;</dt> 
 
<dt>&quot;--no-open-editor&quot;</dt> 
<dd>Do not open the change scripts in an editor. Useful when &quot;rework.open_editor&quot; is true.</dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</dd>
</dl> <h2>Examples</h2>
<p>Rework a change in a project and be prompted for a note.</p>

<pre>  sqitch rework widgets
</pre>
<p>Rework a change and specify the note.</p>

<pre>  sqitch rework sprockets --note 'Reworks the sprockets view.'
</pre>
<p>Rework a change that requires the &quot;users&quot; change from earlier in the plan.</p>

<pre>  sqitch rework contacts --requires users -n 'Reworks the contacts view.'
</pre>
<p>Rework a change that requires multiple changes, including the change named &quot;extract&quot; from a completely different Sqitch project named &quot;utilities&quot;:</p>

<pre>  sqitch rework coffee -r users -r utilities:extract -n 'Mmmmm...coffee!'
</pre>
<p>Rework a change only to the plan used by the &quot;vertica&quot; engine in a project:</p>

<pre>  sqitch rework --change logs vertica -n 'Reworks the logs view in Vertica.'
</pre>
<p>Rework a change in two plans in a project, and generate the scripts only for those plans:</p>

<pre>  sqitch rework -a coolfunctions sqlite.plan pg.plan -n 'Reworks functions.'
</pre> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;rework.all&quot;</dt> 
<dd>Rework the change to all the plans in the project. Useful for multi-plan projects in which changes should be kept in sync. May be overridden by &quot;--all&quot;, &quot;--no-all&quot;, or target, engine, and plan file name arguments.</dd> 
<dt>&quot;rework.open_editor&quot;</dt> 
<dd>Boolean indicating if the rework command should spawn an editor after generating change scripts. When true, equivalent to passing &quot;--edit&quot;. Defaults off.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
