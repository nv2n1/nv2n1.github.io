---
title: "SoTimerQueueSensor(3)"
name: "sotimerqueuesensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotimerqueuesensor/"
description: "SoTimerQueueSensor – abstract base class for sensors dependent on time"
---

<p>SoTimerQueueSensor – abstract base class for sensors dependent on time</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoTimerQueueSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoTimerQueueSensor.h&gt;</code></pre><p>Methods from class SoTimerQueueSensor:</p><pre><code>const SbTime &amp; getTriggerTime()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Timer queue sensors are sensors that trigger themselves at specific times. The timer queue is normally processed as part of a programs main loop when the program is not busy doing something else. Note that processing the timer queue is not asynchronous — the program must re-enter its main loop for timers to be triggered. When the timer queue is processed, all timers scheduled to go off at or before the current time are triggered once, in order from earliest to latest.</p> <h2>METHODS</h2><p><b>const SbTime &amp;	</b><b></b><b>getTriggerTime</b><b>()</b> <br/> <br/> Returns the time at which this sensor is scheduled to be triggered. If the sensor is not scheduled the results are undefined.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>schedule</b><b>()</b> <br/> <br/> Adds this sensor to the timer queue. Subclasses provide methods for setting when the sensor will be triggered.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>unschedule</b><b>()</b> <br/> <br/> If this sensor is scheduled, removes it from the timer queue so that it will not be triggered.</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>isScheduled</b><b>()</b> <br/> <br/> Returns TRUE if this sensor has been scheduled and is waiting in the timer queue to be triggered.</p>
 <h2>SEE ALSO</h2>
<p><b>SoTimerSensor, SoAlarmSensor, SoIdleSensor, SoOneShotSensor, SoDataSensor</b></p>
