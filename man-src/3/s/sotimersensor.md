---
title: "SoTimerSensor(3)"
name: "sotimersensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotimersensor/"
description: "SoTimerSensor – sensor that triggers callback repeatedly at regular intervals"
---

<p>SoTimerSensor – sensor that triggers callback repeatedly at regular intervals</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoTimerQueueSensor &gt; SoTimerSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoTimerSensor.h&gt;</code></pre><p>Methods from class SoTimerSensor:</p><p>SoTimerSensor() SoTimerSensor(SoSensorCB *func, void *data) ~SoTimerSensor() void setBaseTime(const SbTime &amp;base) const SbTime &amp; getBaseTime() const void setInterval(const SbTime &amp;interval) const SbTime &amp; getInterval() const</p><p>Methods from class SoTimerQueueSensor:</p><pre><code>const SbTime &amp; getTriggerTime()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Timer sensors trigger their callback function at regular intervals. For example, a timer might be setup to call its callback function every second on the second by setting the base time to <b>SbTime(0.0)</b> and the interval to <b>SbTime(1.0)</b>. Timers are guaranteed to be triggered only once when the timer queue is processed, so if the application only processes the timer queue once every 5 seconds (because it is busy doing something else) the once-a-second sensor's callback will be called only once every 5 seconds.</p>
<p>Note also that <b>SoTimer</b>s always schedule themselves to be triggered the next even multiple of the interval time after the base time; so, for example, if the once-a-second sensor is triggered at time 2.9 (because the application way busy doing something at time 2.0 and didn't get around to processing the sensor queue for a while) it will reschedule itself to go off at time 3.0, not at time 3.9. If the base time was never set, the sensor would be scheduled for time 3.9.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTimerSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoTimerSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoTimerSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBaseTime</b><b>(const SbTime &amp;base)</b> <br/> <br/> <b>const SbTime &amp;	</b><b></b><b>getBaseTime</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>setInterval</b><b>(const SbTime &amp;interval)</b> <br/> <br/> <b>const SbTime &amp;	</b><b></b><b>getInterval</b><b>() const</b> <br/> <br/> Sets/gets the base time and the interval. The default base time is the time when the sensor is scheduled or rescheduled, and the default interval is 1/30th of a second.</p>
 <h2>SEE ALSO</h2>
<p><b>SoOneShotSensor, SoAlarmSensor, SoTimerQueueSensor, SbTime</b></p>
