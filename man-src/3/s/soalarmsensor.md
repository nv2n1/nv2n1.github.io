---
title: "SoAlarmSensor(3)"
name: "soalarmsensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soalarmsensor/"
description: "SoAlarmSensor – triggers a callback once sometime in the future"
---

<p>SoAlarmSensor – triggers a callback once sometime in the future</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoTimerQueueSensor &gt; SoAlarmSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoAlarmSensor.h&gt;</code></pre><p>Methods from class SoAlarmSensor:</p><p>SoAlarmSensor() SoAlarmSensor(SoSensorCB *func, void *data) ~SoAlarmSensor() void setTime(const SbTime &amp;absTime) void setTimeFromNow(const SbTime &amp;relTime) const SbTime &amp; getTime() const</p><p>Methods from class SoTimerQueueSensor:</p><pre><code>const SbTime &amp; getTriggerTime()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>This type of sensor can be used to schedule a one-time callback for some time in the future. The sensor is not guaranteed to be called at exactly that time, but will be called sometime after the specified time.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoAlarmSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoAlarmSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoAlarmSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTime</b><b>(const SbTime &amp;absTime)</b> <br/> <br/> Sets the sensor to go off at the specified time. You <i>must</i> also call <b>schedule()</b> for the sensor to be triggered. If the sensor is already scheduled, it must be unscheduled and then rescheduled for the change in the trigger time to take effect.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTimeFromNow</b><b>(const SbTime &amp;relTime)</b> <br/> <br/> Sets the sensor to go off the given amount of time from now. You <i>must</i> also call <b>schedule()</b> for the sensor to be triggered. If the sensor is already scheduled, it must be unscheduled and then rescheduled for the change in the trigger time to take effect.</p>
<p> <br/> <br/> <b>const SbTime &amp;	</b><b></b><b>getTime</b><b>() const</b> <br/> <br/> Returns the time at which the sensor is set to be triggered. This is similar to the <b>getTriggerTime</b> method, but returns the time even if the sensor has not yet been scheduled.</p>
 <h2>SEE ALSO</h2>
<p><b>SoOneShotSensor, SoTimerSensor, SoTimerQueueSensor, SbTime</b></p>
