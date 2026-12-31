---
title: "snmp_alarm_register_hr(3)"
name: "snmp_alarm_register_hr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp_alarm_register_hr/"
description: "snmp_alarm_register, snmp_alarm_register_hr, snmp_alarm_unregister – alarm functions"
---

<p>snmp_alarm_register, snmp_alarm_register_hr, snmp_alarm_unregister – alarm functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net-snmp/utilities.h&gt;
unsigned int
snmp_alarm_register(unsigned int seconds,
unsigned int flags,
SNMPAlarmCallback *f_callback,
void *clientarg);
unsigned int
snmp_alarm_register_hr(struct timeval t,
unsigned int flags,
SNMPAlarmCallback *f_callback,
void *clientarg);
void
snmp_alarm_unregister(unsigned int reg);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement support for a generic timer handling mechanism for multiple parts of an application to register function callbacks to happen at a particular time in the future.</p> <h2>USAGE</h2>
<p>The usage is fairly simple and straight-forward: Simply create a function you want called back at some point in the future. The function definition should be similar to:</p> <p><b>void my_callback(unsigned int </b><i>reg</i><b>, void *</b><i>clientarg</i><b>);</b></p> <p>Then, call <b>snmp_alarm_register()</b> to register your callback to be called <i>seconds</i> from now. The <i>flags</i> field should either be <i>SA_REPEAT</i> or <i>NULL.</i> If flags is set with <i>SA_REPEAT,</i> then the registered callback function will be called every <i>seconds.</i> If <i>flags</i> is <i>NULL</i> then the function will only be called once and then removed from the alarm system registration.</p>
<p>The <i>clientarg</i> parameter in the registration function is used only by the client function and is stored and passed back directly to them on every call to the system.</p>
<p>The <b>snmp_alarm_register()</b> function returns a unique <i>unsigned int</i> (which is also passed as the first argument of each callback), which can then be used to remove the callback from the queue at a later point in the future using the <b>snmp_alarm_unregister()</b> function. If the <b>snmp_alarm_register()</b> call fails it returns zero. In particular, note that it is entirely permissible for an alarm function to unregister itself.</p>
<p>The <b>snmp_alarm_register_hr()</b> function is identical in operation to the <b>snmp_alarm_register()</b> function, but takes a <i>struct timeval</i> as a first parameter, and schedules the callback after the period represented by <i>t</i> (the letters <b>hr</b> stand for &quot;high resolution&quot;). The operation of this function is dependent on the provision of the <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) system call by the operating system. If this system call is not available, the alarm will be scheduled as if <b>snmp_alarm_register()</b> had been called with a first argument equal to the value of the <i>tv_sec</i> member of <i>t</i>. See, however, the notes below.</p> <h2>INITIALIZATION</h2>
<p>The <b>init_snmp()</b> function initialises the snmp_alarm subsystem by calling <b>init_snmp_alarm()</b> and then <b>init_alarm_post_config()</b> to set up the first timer to initialise the callback function. These two functions should not be used directly by applications.</p> <h2>NOTES</h2>
<p>The default behaviour of the snmp_alarm subsystem is to request <i>SIGALRM</i> signals from the operating system via the <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2) or <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) system calls. This has the disadvantage, however, that no other part of the application can use the <i>SIGLARM</i> functionality (or, if some other part of the application <i>does</i> use the <i>SIGALRM</i> functionality, the snmp_alarm subsystem will not work correctly).</p>
<p>If your application runs a <b><a href="/docs/linux/man/2-select/">select</a></b>(2)-based event loop, however, there is no need to use <i>SIGALRM</i> for the snmp_alarm subsystem, leaving it available for other parts of the application. This is done by making the following call:</p>

<pre>netsnmp_ds_set_boolean(NETSNMP_DS_LIBRARY_ID, 
                       NETSNMP_DS_LIB_ALARM_DONT_USE_SIG, 1);</pre>
<p>before calling <b>init_snmp()</b>. Then, <b>snmp_select_info()</b> takes alarms into account when calculating the timeout value to be used for <b><a href="/docs/linux/man/2-select/">select</a></b>(2). All you need to do is call <b>run_alarms()</b> when <b><a href="/docs/linux/man/2-select/">select</a></b>(2) times out (return value of zero). This is the approach taken in the agent; see <i>snmpd.c</i>. Furthermore, when using this method, high resolution alarms do not depend on the presence of the <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) system call, although overall precision is of course still determined by the underlying operating system. Recommended.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-netsnmp_session_api/">netsnmp_session_api</a></b>(3), <b><a href="/docs/linux/man/3-default_store/">default_store</a></b>(3), <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2)</p>
