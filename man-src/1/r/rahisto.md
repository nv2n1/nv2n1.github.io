---

title: "rahisto(1)"
name: "rahisto"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rahisto/"
description: "rahisto – print histogram of metrics from argus(8) data."
---

<p><b>rahisto</b> - print histogram of metrics from <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p> <h2>SYNOPSIS</h2>
<pre><code>rahisto [-M histomode] -H bin[L]:range|size ... [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rahisto</b> reads <b>argus</b> data from an <i>argus-data</i> source, sorts the records based on the criteria specified on the command line, and outputs a valid <i>argus-stream</i>.</p> <h2>OPTIONS</h2>
<p>Rahisto, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b><a href="/docs/linux/man/1-rahisto/">rahisto</a>(1)</b> specific options are:</p>

<dl> 
<dt><b>-M nozero</b></dt> 
<dd>Don't print bins that have zero frequencies.</dd> 
<dt><b>-M outlayer</b></dt> 
<dd>Print accumulated stats for outlayer values, i.e. the values that are outside the histogram range.</dd> 
<dt><b>-M perflow</b></dt> 
<dd>Generate multiple histograms. One histogram for each -H option will be generated each flow discovered. The flow model is specified with the -m option. See the <a href="/docs/linux/man/1-racluster/">racluster</a>(1) man page for aggregatable objects. Note that no aggregation takes place as a result of the -m option; this is used only to classify flow records.</dd> 
<dt><b>-m</b><i> aggregation object</i></dt> 
<dd>Supported aggregation objects are listed in the <b><a href="/docs/linux/man/1-racluster/">racluster</a>(1)</b> man page.</dd> 
<dt><b>-H</b><i> [abs] metric bin[L]:range | size</i></dt> 
<dd>Specify histogram options, metric, number of bins, whether to use logorithmic scales, and either a range specification to indicate start and stop times, or just the size of each bin. The optional 'abs' indicates that rahisto should use absolute values for the metric. More than one -H option can be supplied. One histogram per metric will be calculated for the same input data.  </dd> 
<dt>Rahisto supports 112 argus metrics, which include most of the metrics</dt> 
<dd>that can be printed. See ra.1 for metric fields that are supported by the ra* programs. The common metrics include:</dd>
</dl>
 <dl> 
<dt><b>dur</b></dt> 
<dd>record total duration.</dd> 
<dt><b>avgdur</b></dt> 
<dd>record average duration.</dd> 
<dt><b>proto</b></dt> 
<dd>transaction protocol.</dd> 
<dt><b>sport</b></dt> 
<dd>source port number.</dd> 
<dt><b>dport</b></dt> 
<dd>destination port number.</dd> 
<dt><b>stos</b></dt> 
<dd>source TOS byte value.</dd> 
<dt><b>dtos</b></dt> 
<dd>destination TOS byte value.</dd> 
<dt><b>sttl</b></dt> 
<dd>src -&gt; dst TTL value.</dd> 
<dt><b>dttl</b></dt> 
<dd>dst -&gt; src TTL value.</dd> 
<dt><b>[s|d]bytes</b></dt> 
<dd>[src | dst] transaction bytes.</dd> 
<dt><b>[s|d]appbytes</b></dt> 
<dd>[src | dst] application bytes.</dd> 
<dt><b>[s|d]pkts</b></dt> 
<dd>[src | dst] packet count.</dd> 
<dt><b>[s|d]meansz</b></dt> 
<dd>[src | dst] mean packet size.</dd> 
<dt><b>[s|d]load</b></dt> 
<dd>packets per second.</dd> 
<dt><b>[s|d]loss</b></dt> 
<dd>pkts retransmitted or dropped.</dd> 
<dt><b>[s|d]ploss</b></dt> 
<dd>percent pkts retransmitted or dropped.</dd> 
<dt><b>[s|d]rate</b></dt> 
<dd>bits per second.</dd>
</dl>  <h2>INVOCATION</h2>
<p>A sample invocation of <b><a href="/docs/linux/man/1-rahisto/">rahisto</a>(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and generates a frequency distribution histogram for the transaction duration for HTTP traffic.</p>

<pre>% rahisto -H dur 10 -r ~/argus/data/argus*out.gz - port http
 N = 194     mean = 15.928685  stddev = 23.728876  max = 81.354462  min = 0.008055
           median =  0.079948     95% = 59.208977
 Class     Interval         Freq    Rel.Freq     Cum.Freq    
     1   0.000000e+00        123    63.4021%     63.4021%    
     2   8.200000e+00          7     3.6082%     67.0103%    
     3   1.640000e+01         13     6.7010%     73.7113%    
     4   2.460000e+01          9     4.6392%     78.3505%    
     5   3.280000e+01          0     0.0000%     78.3505%    
     6   4.100000e+01          0     0.0000%     78.3505%    
     7   4.920000e+01          6     3.0928%     81.4433%    
     8   5.740000e+01         35    18.0412%     99.4845%    
     9   6.560000e+01          0     0.0000%     99.4845%    
    10   7.380000e+01          1     0.5155%    100.0000%  
</pre>
<p>A sample invocation where the call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and generates a frequency distribution histogram for the round-trip time of arp volleys in <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p>

<pre>% rahisto -H dur 10:0-75u  -R /Vol*/Data/Archive/split/*68/2012/0[23] - arp and dur gt 0
 N = 360     mean = 0.000028  stddev = 0.000007  max = 0.000066  min = 0.000014
           median = 0.000031     95% = 0.000028
             mode = 0.000026
 Class     Interval         Freq    Rel.Freq     Cum.Freq    
     1   0.000000e+00          0     0.0000%      0.0000%    
     2   7.500000e-06          2     0.5556%      0.5556%    
     3   1.500000e-05         63    17.5000%     18.0556%    
     4   2.250000e-05        188    52.2222%     70.2778%    
     5   3.000000e-05         71    19.7222%     90.0000%    
     6   3.750000e-05         23     6.3889%     96.3889%    
     7   4.500000e-05         10     2.7778%     99.1667%    
     8   5.250000e-05          2     0.5556%     99.7222%    
     9   6.000000e-05          1     0.2778%    100.0000%    
    10   6.750000e-05          0     0.0000%    100.0000% 
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/1-racluster/">racluster</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
