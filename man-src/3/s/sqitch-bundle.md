---
title: "sqitch-bundle(3)"
name: "sqitch-bundle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-bundle/"
description: "sqitch-bundle – Bundle a Sqitch project for distribution"
---

<p>sqitch-bundle - Bundle a Sqitch project for distribution</p> <h2>Synopsis</h2>
<pre><code>  sqitch bundle [options]
  sqitch bundle --dest-dir widgets-1.0.0
  sqitch bundle --all
  sqitch bundle pg mysql</code></pre><h2>Description</h2>
<p>This command bundles up a sqitch project for distribution. At its simplest, it copies the project configuration file, plan files, and all of the change scripts to a directory. This directory can then be packaged up for distribution (as a tarball, RPM, etc.).</p>
<p>By default, the &quot;bundle&quot; command will bundle the plan and scripts for the default plan and top directory, as defined by the core configuration and command-line options. Pass the &quot;--all&quot; option to have it iterate over all known plans and top directories (as specified for engines and targets) and bundle them all. This works well for creating a a single bundle with all plans and scripts.</p>
<p>To specify which plans an top directories to bundle, pass the target, engine, or plan file names as arguments. See &quot;Examples&quot; for examples.</p>
<ul> <li>Engine names</li> <li>Target names</li> <li>Plan file names</li>
</ul>
<p>The bundle command also allows you to limit bundled changes to a subset of those in a plan. When bundling a single plan, use the &quot;--from&quot; and/or &quot;--to&quot; options to do the limiting. When using multiple plans, specify the changes after each target argument. In either case, the changes can be specified in any way documented on sqitchchanges. See &quot;Examples&quot; for examples.</p> <h2>Options</h2>
<dl> 
<dt>&quot;--dest-dir&quot;</dt> 
 
<dt>&quot;--dir&quot;</dt> 
<dd>The name of the directory in which to bundle the project. The configuration file will be created in this directory, and all top, deploy, revert, and verify directories will be created relative to it. Defaults to <i>bundle</i>.</dd> 
<dt>&quot;--from&quot;</dt> 
<dd>The change from which to start bundling. If you need to bundle up only a subset of a plan, specify a change (using a supported change specification from which to start the bundling via this option. This option is probably only useful when bundling a single plan.</dd> 
<dt>&quot;--to&quot;</dt> 
<dd>The change to which to end bundling. If you need to bundle up only a subset of a plan, specify a change (using a supported change specification that should be the last change to be included in the bundle. This option is probably only useful when bundling a single plan.</dd> 
<dt>&quot;-a&quot;</dt> 
 
<dt>&quot;--all&quot;</dt> 
<dd>Bundle all the project plans and their associated scripts. Cannot be mixed with target, engine, or plan file name arguments; doing so will result in an error. Useful for multi-plan projects that should have all the plans bundled together. Overrides the value of the &quot;bundle.all&quot; configuration; use &quot;--no-all&quot; to override a true &quot;bundle.all&quot; configuration.</dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;bundle.dest_dir&quot;</dt> 
<dd>The name of the directory in which to bundle the project.</dd>
</dl> <h2>Examples</h2>
<p>Bundle a Sqitch project with the default plan and scripts into <i>bundle</i>:</p>

<pre>  sqitch bundle
</pre>
<p>Bundle a Sqitch project with all plans and scripts into <i>bundle</i>:</p>

<pre>  sqitch bundle --all
</pre>
<p>Bundle a Sqitch project into <i>BUILDROOT/MyProj</i>:</p>

<pre>  sqitch bundle --dest-dir BUILDROOT/MyProj
</pre>
<p>Bundle a project including changes &quot;adduser&quot; through &quot;@v1.0&quot;:</p>

<pre>  sqitch bundle --from adduser --to @v1.0
</pre>
<p>Bundle a the &quot;pg&quot; engine plans with changes &quot;adduser&quot; through &quot;@v1.0&quot;, and the &quot;sqlite&quot; engine with changes from the start of the plan up to &quot;widgets&quot;:</p>

<pre>  sqitch bundle pg adduser @v1.0 sqlite @ROOT wigets
</pre>
<p>Bundle just the files necessary to execute the plan for the &quot;pg&quot; engine:</p>

<pre>  sqitch bundle pg
</pre>
<p>Bundle the files necessary for two plan files:</p>

<pre>  sqitch bundle sqlite/sqitch.plan mysql/sqitch.plan
</pre> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
