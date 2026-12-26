---
title: "collectd-threshold(5)"
name: "collectd-threshold"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-threshold/"
description: "collectd-threshold – Documentation of collectd's Threshold plugin"
---

<p>collectd-threshold – Documentation of collectd's Threshold plugin</p> <h2>SYNOPSIS</h2>
<pre><code> LoadPlugin "threshold"
 &lt;Plugin "threshold"&gt;
   &lt;Type "foo"&gt;
     WarningMin    0.00
     WarningMax 1000.00
     FailureMin    0.00
     FailureMax 1200.00
     Invert false
     Instance "bar"
   &lt;/Type&gt;
 &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Starting with version 4.3.0 <i>collectd</i> has support for <b>monitoring</b>. By that we mean that the values are not only stored or sent somewhere, but that they are judged and, if a problem is recognized, acted upon. The only action the <i>Threshold plugin</i> takes itself is to generate and dispatch a <i>notification</i>. Other plugins can register to receive notifications and perform appropriate further actions.</p>
<p>Since systems and what you expect them to do differ a lot, you can configure <i>thresholds</i> for your values freely. This gives you a lot of flexibility but also a lot of responsibility.</p>
<p>Every time a value is out of range, a notification is dispatched. This means that the idle percentage of your CPU needs to be less then the configured threshold only once for a notification to be generated. There's no such thing as a moving average or similar - at least not now.</p>
<p>Also, all values that match a threshold are considered to be relevant or &quot;interesting&quot;. As a consequence collectd will issue a notification if they are not received for <b>Timeout</b> iterations. The <b>Timeout</b> configuration option is explained in section &quot;GLOBAL OPTIONS&quot; in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5). If, for example, <b>Timeout</b> is set to &quot;2&quot; (the default) and some hosts sends its CPU statistics to the server every 60 seconds, a notification will be dispatched after about 120 seconds. It may take a little longer because the timeout is checked only once each <b>Interval</b> on the server.</p>
<p>When a value comes within range again or is received after it was missing, an &quot;OKAY-notification&quot; is dispatched.</p> <h2>CONFIGURATION</h2>
<p>Here is a configuration example to get you started. Read below for more information.</p>

<pre> LoadPlugin &quot;threshold&quot;
 &lt;Plugin &quot;threshold&quot;&gt;
   &lt;Type &quot;foo&quot;&gt;
     WarningMin    0.00
     WarningMax 1000.00
     FailureMin    0.00
     FailureMax 1200.00
     Invert false
     Instance &quot;bar&quot;
   &lt;/Type&gt;
   
   &lt;Plugin &quot;interface&quot;&gt;
     Instance &quot;eth0&quot;
     &lt;Type &quot;if_octets&quot;&gt;
       FailureMax 10000000
       DataSource &quot;rx&quot;
     &lt;/Type&gt;
   &lt;/Plugin&gt;
   
   &lt;Host &quot;hostname&quot;&gt;
     &lt;Type &quot;cpu&quot;&gt;
       Instance &quot;idle&quot;
       FailureMin 10
     &lt;/Type&gt;
   
     &lt;Plugin &quot;memory&quot;&gt;
       &lt;Type &quot;memory&quot;&gt;
         Instance &quot;cached&quot;
         WarningMin 100000000
       &lt;/Type&gt;
     &lt;/Plugin&gt;
   
     &lt;Type &quot;load&quot;&gt;
        DataSource &quot;midterm&quot;
        FailureMax 4
        Hits 3
        Hysteresis 3
     &lt;/Type&gt;
   &lt;/Host&gt;
 &lt;/Plugin&gt;
</pre>
<p>There are basically two types of configuration statements: The &quot;Host&quot;, &quot;Plugin&quot;, and &quot;Type&quot; blocks select the value for which a threshold should be configured. The &quot;Plugin&quot; and &quot;Type&quot; blocks may be specified further using the &quot;Instance&quot; option. You can combine the block by nesting the blocks, though they must be nested in the above order, i.e. &quot;Host&quot; may contain either &quot;Plugin&quot; and &quot;Type&quot; blocks, &quot;Plugin&quot; may only contain &quot;Type&quot; blocks and &quot;Type&quot; may not contain other blocks. If multiple blocks apply to the same value the most specific block is used.</p>
<p>The other statements specify the threshold to configure. They <b>must</b> be included in a &quot;Type&quot; block. Currently the following statements are recognized:</p>
<dl> 
<dt><b>FailureMax</b> <i>Value</i></dt> 
 
<dt><b>WarningMax</b> <i>Value</i></dt> 
<dd>Sets the upper bound of acceptable values. If unset defaults to positive infinity. If a value is greater than <b>FailureMax</b> a <b>FAILURE</b> notification will be created. If the value is greater than <b>WarningMax</b> but less than (or equal to) <b>FailureMax</b> a <b>WARNING</b> notification will be created.</dd> 
<dt><b>FailureMin</b> <i>Value</i></dt> 
 
<dt><b>WarningMin</b> <i>Value</i></dt> 
<dd>Sets the lower bound of acceptable values. If unset defaults to negative infinity. If a value is less than <b>FailureMin</b> a <b>FAILURE</b> notification will be created. If the value is less than <b>WarningMin</b> but greater than (or equal to) <b>FailureMin</b> a <b>WARNING</b> notification will be created.</dd> 
<dt><b>DataSource</b> <i>DSName</i></dt> 
<dd>Some data sets have more than one &quot;data source&quot;. Interesting examples are the &quot;if_octets&quot; data set, which has received (&quot;rx&quot;) and sent (&quot;tx&quot;) bytes and the &quot;disk_ops&quot; data set, which holds &quot;read&quot; and &quot;write&quot; operations. The system load data set, &quot;load&quot;, even has three data sources: &quot;shortterm&quot;, &quot;midterm&quot;, and &quot;longterm&quot;. <p>Normally, all data sources are checked against a configured threshold. If this is undesirable, or if you want to specify different limits for each data source, you can use the <b>DataSource</b> option to have a threshold apply only to one data source.</p> </dd> 
<dt><b>Invert</b> <b>true</b>|<b>false</b></dt> 
<dd>If set to <b>true</b> the range of acceptable values is inverted, i.e. values between <b>FailureMin</b> and <b>FailureMax</b> (<b>WarningMin</b> and <b>WarningMax</b>) are not okay. Defaults to <b>false</b>.</dd> 
<dt><b>Persist</b> <b>true</b>|<b>false</b></dt> 
<dd>Sets how often notifications are generated. If set to <b>true</b> one notification will be generated for each value that is out of the acceptable range. If set to <b>false</b> (the default) then a notification is only generated if a value is out of range but the previous value was okay. <p>This applies to missing values, too: If set to <b>true</b> a notification about a missing value is generated once every <b>Interval</b> seconds. If set to <b>false</b> only one such notification is generated until the value appears again.</p> </dd> 
<dt><b>PersistOK</b> <b>true</b>|<b>false</b></dt> 
<dd>Sets how OKAY notifications act. If set to <b>true</b> one notification will be generated for each value that is in the acceptable range. If set to <b>false</b> (the default) then a notification is only generated if a value is in range but the previous value was not.</dd> 
<dt><b>Percentage</b> <b>true</b>|<b>false</b></dt> 
<dd>If set to <b>true</b>, the minimum and maximum values given are interpreted as percentage value, relative to the other data sources. This is helpful for example for the &quot;df&quot; type, where you may want to issue a warning when less than 5 % of the total space is available. Defaults to <b>false</b>.</dd> 
<dt><b>Hits</b> <i>Value</i></dt> 
<dd>Sets the number of occurrences which the threshold must be raised before to dispatch any notification or, in other words, the number of <b>Interval</b>s that the threshold must be match before dispatch any notification.</dd> 
<dt><b>Hysteresis</b> <i>Value</i></dt> 
<dd>Sets the hysteresis value for threshold. The hysteresis is a method to prevent flapping between states, until a new received value for a previously matched threshold down below the threshold condition (<b>WarningMax</b>, <b>FailureMin</b> or everything else) minus the hysteresis value, the failure (respectively warning) state will be keep.</dd> 
<dt><b>Interesting</b> <b>true</b>|<b>false</b></dt> 
<dd>If set to <b>true</b> (the default), a notification with severity &quot;FAILURE&quot; will be created when a matching value list is no longer updated and purged from the internal cache. When this happens depends on the <i>interval</i> of the value list and the global <b>Timeout</b> setting. See the <b>Interval</b> and <b>Timeout</b> settings in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details. If set to <b>false</b>, this event will be ignored.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo at collectd.org&gt;</p>
