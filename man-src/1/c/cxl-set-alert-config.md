---
title: "cxl-set-alert-config(1)"
name: "cxl-set-alert-config"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-set-alert-config/"
description: "cxl-set-alert-config – set the warning alert threshold on a CXL memdev"
---

<p>cxl-set-alert-config – set the warning alert threshold on a CXL memdev</p> <h2>SYNOPSIS</h2>
<pre><code>cxl set-alert-config &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>CXL device raises an alert when its health status is changed. Critical alert shall automatically be configured by the device after a device reset. If supported, programmable warning thresholds also be initialized to vendor recommended defaults, then could be configured by the user.</p>
<p>Use this command to configure warning alert thresholds of a device. Having issued this command, the newly requested warning thresholds would override the previously programmed warning thresholds.</p>
<p>To enable warning alert, set both <i>threshold=value</i> and <i>alert=on</i>. To disable warning alert, set only <i>alert=off</i>. Other cases would cause errors.</p>
<p>Use &quot;cxl list -m &lt;memdev&gt; -A&quot; to examine the programming warning threshold capabilities of a device.</p> <h2>EXAMPLES</h2>
<p>Set warning threshold to 30 and enable alert for life used.</p>
 <pre># cxl set-alert-config mem0 --life-used-threshold=30 --life-used-alert=on
{
  &quot;memdev&quot;:&quot;mem0&quot;,
  &quot;ram_size&quot;:&quot;1024.00 MiB (1073.74 MB)&quot;,
  &quot;alert_config&quot;:{
    &quot;life_used_prog_warn_threshold_valid&quot;:true,
    &quot;dev_over_temperature_prog_warn_threshold_valid&quot;:false,
    &quot;dev_under_temperature_prog_warn_threshold_valid&quot;:false,
    &quot;corrected_volatile_mem_err_prog_warn_threshold_valid&quot;:false,
    &quot;corrected_pmem_err_prog_warn_threshold_valid&quot;:false,
    &quot;life_used_prog_warn_threshold_writable&quot;:true,
    &quot;dev_over_temperature_prog_warn_threshold_writable&quot;:true,
    &quot;dev_under_temperature_prog_warn_threshold_writable&quot;:true,
    &quot;corrected_volatile_mem_err_prog_warn_threshold_writable&quot;:true,
    &quot;corrected_pmem_err_prog_warn_threshold_writable&quot;:true,
    &quot;life_used_crit_alert_threshold&quot;:75,
    &quot;life_used_prog_warn_threshold&quot;:30,
    &quot;dev_over_temperature_crit_alert_threshold&quot;:0,
    &quot;dev_under_temperature_crit_alert_threshold&quot;:0,
    &quot;dev_over_temperature_prog_warn_threshold&quot;:0,
    &quot;dev_under_temperature_prog_warn_threshold&quot;:0,
    &quot;corrected_volatile_mem_err_prog_warn_threshold&quot;:0,
    &quot;corrected_pmem_err_prog_warn_threshold&quot;:0
  },
  &quot;serial&quot;:&quot;0&quot;,
  &quot;host&quot;:&quot;0000:0d:00.0&quot;
}
cxl memdev: cmd_set_alert_config: set alert configuration 1 mem</pre> <p>Disable warning alert for life_used.</p>
 <pre># cxl set-alert-config mem0 --life-used-alert=off
{
  &quot;memdev&quot;:&quot;mem0&quot;,
  &quot;ram_size&quot;:&quot;1024.00 MiB (1073.74 MB)&quot;,
  &quot;alert_config&quot;:{
    &quot;life_used_prog_warn_threshold_valid&quot;:false,
    &quot;dev_over_temperature_prog_warn_threshold_valid&quot;:false,
    &quot;dev_under_temperature_prog_warn_threshold_valid&quot;:false,
    &quot;corrected_volatile_mem_err_prog_warn_threshold_valid&quot;:false,
    &quot;corrected_pmem_err_prog_warn_threshold_valid&quot;:false,
    &quot;life_used_prog_warn_threshold_writable&quot;:true,
    &quot;dev_over_temperature_prog_warn_threshold_writable&quot;:true,
    &quot;dev_under_temperature_prog_warn_threshold_writable&quot;:true,
    &quot;corrected_volatile_mem_err_prog_warn_threshold_writable&quot;:true,
    &quot;corrected_pmem_err_prog_warn_threshold_writable&quot;:true,
    &quot;life_used_crit_alert_threshold&quot;:75,
    &quot;life_used_prog_warn_threshold&quot;:30,
    &quot;dev_over_temperature_crit_alert_threshold&quot;:0,
    &quot;dev_under_temperature_crit_alert_threshold&quot;:0,
    &quot;dev_over_temperature_prog_warn_threshold&quot;:0,
    &quot;dev_under_temperature_prog_warn_threshold&quot;:0,
    &quot;corrected_volatile_mem_err_prog_warn_threshold&quot;:0,
    &quot;corrected_pmem_err_prog_warn_threshold&quot;:0
  },
  &quot;serial&quot;:&quot;0&quot;,
  &quot;host&quot;:&quot;0000:0d:00.0&quot;
}
cxl memdev: cmd_set_alert_config: set alert configuration 1 mem</pre> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-L, --life-used-threshold=</p>
<p>Set &lt;value&gt; for the life used warning alert threshold.</p>
<p>--life-used-alert=</p>
<p>Enable or disable the life used warning alert. Options are <i>on</i> or <i>off</i>.</p>
<p>-O, --over-temperature-threshold=</p>
<p>Set &lt;value&gt; for the device over temperature warning alert threshold.</p>
<p>--over-temperature-alert=</p>
<p>Enable or disable the device over temperature warning alert. Options are <i>on</i> or <i>off</i>.</p>
<p>-U, --under-temperature-threshold=</p>
<p>Set &lt;value&gt; for the device under temperature warning alert threshold.</p>
<p>--under-temperature-alert=</p>
<p>Enable or disable the device under temperature warning alert. Options are <i>on</i> or <i>off</i>.</p>
<p>-V, --volatile-mem-err-threshold=</p>
<p>Set &lt;value&gt; for the corrected volatile memory error warning alert threshold.</p>
<p>--volatile-mem-err-alert=</p>
<p>Enable or disable the corrected volatile memory error warning alert. Options are <i>on</i> or <i>off</i>.</p>
<p>-P, --pmem-err-threshold=</p>
<p>Set &lt;value&gt; for the corrected persistent memory error warning alert threshold.</p>
<p>--pmem-err-alert=</p>
<p>Enable or disable the corrected persistent memory error warning alert. Options are <i>on</i> or <i>off</i>.</p>
<p>-v, --verbose</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p> <h2>SEE ALSO</h2>
<p>CXL-3.0 8.2.9.8.3.3</p>
