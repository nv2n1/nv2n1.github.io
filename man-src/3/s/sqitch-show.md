---
title: "sqitch-show(3)"
name: "sqitch-show"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-show/"
description: "sqitch-show – Show object information or script contents"
---

<p>sqitch-show - Show object information or script contents</p> <h2>Synopsis</h2>
<pre><code>  sqitch show [options] &lt;type&gt; &lt;object&gt;</code></pre><h2>Description</h2>
<p>Shows information about Sqitch objects. The first argument must be the type of object to show, and the second must be a key identifier for the object in the plan. The second argument must be a a change name or tag as specified in sqitchchanges. The supported types include:</p>
<dl> 
<dt>&quot;change&quot;</dt> 
<dd>A change object. Outputs the text used to generate the change SHA1 ID.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>A tag. Outputs the text used to generate the tag SHA1 ID.</dd> 
<dt>&quot;deploy&quot;</dt> 
<dd>A change deploy script.</dd> 
<dt>&quot;revert&quot;</dt> 
<dd>A change revert script.</dd> 
<dt>&quot;verify&quot;</dt> 
<dd>A change verify script.</dd>
</dl> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database, the plan for which should be read before deciding what object to show. This option should be the name of a target in the configuration.</dd> 
<dt>&quot;-e&quot;</dt> 
 
<dt>&quot;--exists&quot;</dt> 
<dd>Suppress all output; instead exit with zero status if &quot;&lt;object&gt;&quot; exists and is a valid object.</dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</dd>
</dl> <h3>Examples</h3>
<ul> <li>Show information about a specific change:  <pre>  sqitch show change add_users_table
    </pre> </li> <li>Show information about a change by ID:  <pre>  sqitch show change be7cd00571d7151eacb0691e825dfc8980cc14ff
    </pre> </li> <li>Show the most recent change info:  <pre>  sqitch show change @HEAD
    </pre> </li> <li>Show information about a tag:  <pre>  sqitch show tag @beta1
    </pre> </li> <li>Show the contents of a deploy file:  <pre>  sqitch show deploy add_users_table@HEAD
    </pre> </li>
</ul> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
