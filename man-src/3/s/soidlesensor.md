---
title: "SoIdleSensor(3)"
name: "soidlesensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soidlesensor/"
description: "SoIdleSensor – sensor for one-time only callbacks when the application is idle"
---

<p>SoIdleSensor – sensor for one-time only callbacks when the application is idle</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor &gt; SoIdleSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoIdleSensor.h&gt;</code></pre><p>Methods from class SoIdleSensor:</p><pre><code>SoIdleSensor()
SoIdleSensor(SoSensorCB *func, void *data)
~SoIdleSensor()</code></pre><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>An idle sensor is almost exactly like an <b>SoOneShotSensor</b>, except that it is only triggered when there are no timer queue sensors waiting to be triggered and there are no events waiting to be processed; that is, idle sensors will not be triggered if the delay queue is processed because the delay queue timeout expires. If the delay queue timeout is disabled (see <b>SoDB::setDelaySensorTimeout()</b>.), idle and one-shot sensors are exactly the same.</p>
<p>Note that idle sensors do not reschedule themselves. Inventor 1 idle sensors were always scheduled; call <b>schedule()</b> in the callback function to duplicate that behavior.</p>
<p>See the <b>SoOneShotSensor</b> manual page for more information.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoIdleSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoIdleSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoIdleSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
 <h2>SEE ALSO</h2>
<p><b>SoOneShotSensor, SoDelayQueueSensor</b></p>
