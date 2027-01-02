---
title: "r2test.conf(5)"
name: "r2test-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-r2test-conf/"
description: "r2test.conf – OpenR2 r2test program configuration file"
---

<p>r2test.conf – OpenR2 r2test program configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/openr2/r2test.conf</code></pre><h2>DESCRIPTION</h2>
<p>This file defines the behavior of the <b>r2test</b> program</p>
<p>This file works pretty much like Asterisk zapata.conf file, the <b>channel</b> parameter will create a R2 context with the specified range of channels and will take all the preceding parameters as configuration.</p> <h2>SYNTAX</h2>
<p>No spaces are allowed in parameter definition, lines starting with <b>#</b> or spaces will be ignored</p>
<p>This definition will not be read properly</p>
<p><i>param = value</i></p>
<p>This definition will be read fine</p>
<p><i>param=value</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>category</b>=<i>&lt;NATIONAL_SUBSCRIBER, NATIONAL_PRIORITY_SUBSCRIBER, INTERNATIONAL_SUBSCRIBER, INTERNATIONAL_PRIORITY_SUBSCRIBER&gt;</i></dt> 
<dd>Defines the call category of subscriber. Defaults to <i>NATIONAL_SUBSCRIBER</i></dd> 
<dt><b>loglevel</b>=<i>&lt;all,error,warning,debug,notice,cas,mf,stack,nothing&gt;</i></dt> 
<dd>Defines the log level for debugging purposes. Defaults to <i>all</i> <p><b>error, warning, debug, notice</b> These options are self-descriptive</p> <p><b>cas</b> is for logging ABCD CAS tx and rx</p> <p><b>mf</b> is for logging of the Multi Frequency tones</p> <p><b>stack</b> is for very verbose output of the channel and context call stack, only useful if you are debugging a crash or want to learn how the library works. The stack logging will be only enabled if the OpenR2 library was compiled with -DOR2_TRACE_STACKS</p> <p><b>all</b> is a special value to log all the activity</p> <p><b>nothing</b> is a clean-up value, in case you want to not log any activity for a channel or group of channels</p> <p>You can mix up values, like: <b>loglevel</b>=<i>error,debug,mf</i> to log just <b>error</b>, <b>debug</b> and multi frequency messages</p>  </dd> 
<dt><b>callfile</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Call files useful to debug signaling issues are dumped in the current directory if this parameter is enabled. Defaults to <i>no</i>  </dd> 
<dt><b>variant</b>=<i>&lt;br,mx,ar,itu&gt;</i></dt> 
<dd>R2 country variant. Defaults to <i>mx</i>  </dd> 
<dt><b>maxani</b></dt> 
<dd>How much ANI to expect. Defaults to 10  </dd> 
<dt><b>maxdnis</b></dt> 
<dd>How much DNIS to expect. Defaults to 4  </dd> 
<dt><b>getanifirst</b>=&lt;yes|no&gt;</dt> 
<dd>Whether or not we want to request ANI first. Defaults to <i>no</i>  </dd> 
<dt><b>usedahdimf</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Whether to use the built-in OpenR2 MF tone generation or DAHDI MF tone generation. DAHDI is faster since it does not require to copy user space buffers to the kernel, however this option will only be available when the configure script detects DAHDI support for MF R2 tone generation. Defaults to <i>no</i>  </dd> 
<dt><b>mfthreshold</b></dt> 
<dd>MF threshold in milliseconds. This is the amount of time a R2 MF signal is required to be ON or OFF after has been detected to be handled. 0 means as soon as we detect a signal we handle it. This aids when a buggy generator or detector causes small false positives. Defaults to <i>0</i>  </dd> 
<dt><b>mfbacktimeout</b></dt> 
<dd>MF backward timeout in milliseconds to use OpenR2 default just specify any negative number or comment this line. Defaults to <i>-1</i>  </dd> 
<dt><b>meteringpulsetimeout</b></dt> 
<dd>Value in milliseconds for the metering pulse timeout, any negative value means <i>default</i>. Defaults to <i>-1</i>  </dd> 
<dt><b>collectcalls</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Whether to accept collect calls (see also <b>doubleanswer</b>). Defaults to <i>no</i>  </dd> 
<dt><b>doubleanswer</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>This option are related but independent of <b>collectcalls</b>. If you have problems to block collect calls using Group B signals (<b>collectcalls</b>), enable this option. Defaults to <i>no</i>  </dd> 
<dt><b>immediateaccept</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Whether to skip Group B/II signals and go directly to the accepted state for an incoming call. Defaults to <i>no</i>  </dd> 
<dt><b>advancedprotocolfile</b></dt> 
<dd>This option is for advanced users only! Define a file that contains hacks to R2 protocol. This allow advanced users to fine tune the library or make test with specific scenarios to include in the library in the future.  </dd> 
<dt><b>playaudio</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>This feature allows you to play an alaw audio file for incoming/outgoing calls. Defaults to <i>no</i>  </dd> 
<dt><b>audiofile</b></dt> 
<dd>If you set <b>playaudio</b>=<i>yes</i> you should provide the path to the audio file  </dd> 
<dt><b>channel</b></dt> 
<dd>Define range of channels to configure using previous options. The channel range must be specified, unless you will use only one channel. If this option is specified after <b>dnid</b>, <b>cid</b> and <b>caller</b> that options will be used. Defaults to <p>channel=1-15 <br/> channel=17-31</p>  </dd> 
<dt><b>dnid</b></dt> 
<dd>Defines the destination number. Only used if .B caller = yes  </dd> 
<dt><b>cid</b></dt> 
<dd>Defines the caller id number. Only used if .B caller = yes   </dd> 
<dt><b>caller</b>=<i>&lt;yes|no&gt;</i></dt> 
<dd>Whether or not the group of channels will start a call to the specified dnid. Defaults to <i>yes</i>   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/openr2/r2test.conf</i></dt> 
 
<dt><i>/etc/openr2/r2proto.conf</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>r2test(8)</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Alexandre Cavalcante Alencar <br/> &lt;alexandre.alencar@gmail.com&gt;</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
