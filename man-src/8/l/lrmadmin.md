---
title: "lrmadmin(8)"
name: "lrmadmin"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lrmadmin/"
description: "lrmadmin – Part of the Linux-HA project"
---

<p>lrmadmin – Part of the Linux-HA project</p> <h2>DESCRIPTION</h2>
<p>lrmadmin <b>-d</b>,--daemon</p>
<p><b>-A</b>,--add &lt;rscid&gt; &lt;raclass&gt; &lt;ratype&gt; &lt;provider|NULL&gt; [&lt;rsc_params_list&gt;]</p>
<p><b>-D</b>,--delete &lt;rscid&gt;</p>
<p><b>-F</b>,--flush &lt;rscid&gt;</p>
<p><b>-X</b>,--fail &lt;rscid&gt; [&lt;fail_rc&gt; [&lt;fail_reason&gt;]]</p>
<p><b>-E</b>,--execute &lt;rscid&gt; &lt;operator&gt; &lt;timeout&gt; &lt;interval&gt; &lt;target_rc|EVERYTIME|CHANGED&gt; [&lt;operator_parameters_list&gt;]</p>
<p><b>-S</b>,--state &lt;rscid&gt; [-n &lt;fake_name&gt;]</p>
<p><b>-L</b>,--listall</p>
<p><b>-I</b>,--information &lt;rsc_id&gt;</p>
<p><b>-C</b>,--raclass_supported</p>
<p><b>-T</b>,--ratype_supported &lt;raclass&gt;</p>
<p><b>-O</b>,--all metadata of this class &lt;raclass&gt;</p>
<p><b>-M</b>,--metadata &lt;raclass&gt; &lt;ratype&gt; &lt;provider|NULL&gt;</p>
<p><b>-P</b>,--provider &lt;raclass&gt; &lt;ratype&gt;</p>
<p><b>-p</b>,--set_lrmd_param &lt;name&gt; &lt;value&gt;</p>
<p><b>-g</b>,--get_lrmd_param &lt;name&gt;</p>
<p><b>-v</b>,--version</p>
<p><b>-h</b>,--help</p>
