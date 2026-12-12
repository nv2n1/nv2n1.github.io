---

title: "euwatch-describe-alarms-for-metric(1)"
name: "euwatch-describe-alarms-for-metric"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euwatch-describe-alarms-for-metric/"
description: "euwatch-describe-alarms-for-metric – Describe alarms for a single metric."
---

<p> euwatch-describe-alarms-for-metric &#8211; Describe alarms for a single metric.</p>
<h2>SYNOPSIS</h2>
<p> euwatch-describe-alarms-for-metric <code>--metric-name</code> METRIC <code>--namespace</code></p>
<dl>
<dt>NAMESPACE</dt>
<dd> [&#8211;dimensions KEY1=VALUE1,KEY2=VALUE2,&#8230;] [&#8211;period SECONDS] [&#8211;show-long] [&#8211;statistic {Average,Maximum,Minimum,SampleCount,Sum}] [&#8211;unit UNIT] [&#8211;show-empty-fields] [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Describe alarms for a single metric.</p>
<h2>DESCRIPTION</h2>
<p> Note that all of an alarm&#8217;s metrics must match exactly to obtain any results.</p>
<h3>optional arguments:</h3>
<dl>
<dt><code>--metric-name</code> METRIC</dt>
<dd> name of the metric (required)</dd>
<dt><code>--namespace</code> NAMESPACE</dt>
<dd> namespace of the metric (required)</dd>
<dt><code>--dimensions</code> KEY1=VALUE1,KEY2=VALUE2,&#8230;</dt>
<dd> dimensions of the metric</dd>
<dt><code>--period</code> SECONDS</dt>
<dd> period over which statistics are applied</dd>
<dt><code>--show-long</code></dt>
<dd> show all of the alarms&#8217; info</dd>
<dt><code>--statistic</code> {Average,Maximum,Minimum,SampleCount,Sum}</dt>
<dd> statistic of the metric on which to trigger alarms</dd>
<dt><code>--unit</code> UNIT</dt>
<dd> unit of measurement for statistics</dd>
<dt><code>--show-empty-fields</code></dt>
<dd> show empty values as &quot;(nil)&quot;</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> instance monitoring service endpoint URL</dd>
<dt><code>--region</code> USER [at] REGION</dt>
<dd> region and/or user names to search when looking up config file data</dd>
<dt> <code>-I</code> KEY_ID, <code>--access-key-id</code> KEY_ID</dt>
<dt> <code>-S</code> KEY, <code>--secret-key</code> KEY</dt>
<dt> <code>--security-token</code> TOKEN</dt>
<dt><code>--debug</code></dt>
<dd>show debugging output</dd>
<dt><code>--debugger</code></dt>
<dd> launch interactive debugger on error</dd>
<dt><code>--version</code></dt>
<dd> show the program&#8217;s version and exit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help message and exit </dd>
</dl>
