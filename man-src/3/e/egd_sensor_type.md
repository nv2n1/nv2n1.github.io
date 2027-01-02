---
title: "egd_sensor_type(3)"
name: "egd_sensor_type"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_sensor_type/"
description: "egd_sensor_type, egd_sensor_name – Get the id or name of a sensor type"
---

<p>egd_sensor_type, egd_sensor_name – Get the id or name of a sensor type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_sensor_type(const char* sname);
const char* egd_sensor_name(int stype);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_sensor_type</b>() returns the identifier code of the sensor type named <i>sname</i>. <b>egd_sensor_name</b>() is the reverse process: it retrieves the name of the sensor type identified by <i>stype</i>.</p>
<p>Depending on which acquisition devices have been accessed by the library, the sensor type identifier for a given name may be different from a previous program execution. However once a association has been established it is ensured that it will remain the same until the process termination. Additionally, the sensor types named &quot;<b>eeg</b>&quot;, &quot;<b>trigger</b>&quot; and &quot;<b>undefined</b>&quot; are always associated respectively to <b>0</b>, <b>1</b> and <b>2</b>.</p> <h2>RETURN VALUE</h2>
<p>In case of success, <b>egd_sensor_type</b>() returns a non negative value corresponding to the identifier of the sensor type called <i>name</i>. Otherwise it returns -1.</p>
<p>In case of success, <b>egd_sensor_name</b>() returns the name of the sensor type identified by <i>stype</i>. Otherwise, NULL is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_sensor_type</b>() or <b>egd_sensor_name</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sname</i> is NULL or refers to an unknown sensor type or if <i>stype</i> is not a known sensor type identifier.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_get_numch</b>(3) <b>egd_get_cap</b>(3)</p>
