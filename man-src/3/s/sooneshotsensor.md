---
title: "SoOneShotSensor(3)"
name: "sooneshotsensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sooneshotsensor/"
description: "SoOneShotSensor – sensor for one-time only callbacks"
---

<p>SoOneShotSensor – sensor for one-time only callbacks</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor &gt; SoOneShotSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoOneShotSensor.h&gt;</code></pre><p>Methods from class SoOneShotSensor:</p><pre><code>SoOneShotSensor()
SoOneShotSensor(SoSensorCB *func, void *data)
~SoOneShotSensor()</code></pre><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>A one-shot sensor is triggered once after it is scheduled, when the delay queue is processed. Like all delay queue sensors, one-shot sensors with a non-zero priority are just added to the delay queue when scheduled; if they are scheduled again before the delay queue is processed nothing happens, and they are guaranteed to be called only once when the delay queue is processed. For example, a one-shot sensor whose callback function redraws the scene might be scheduled whenever the scene graph changes and whenever a window-system event reporting that the window changed size occurs. By using a one-shot, the scene will only be redrawn once even if a window-changed-size event occurs just after the scene graph is modified (or if several window-changed-size events occur in a row).</p>
<p>Calling <b>schedule()</b> in the callback function is a useful way of getting something to happen repeatedly as often as possible, while still handling events and timeouts.</p>
<p>A priority 0 one-shot sensor isn't very useful, since scheduling it is exactly the same as directly calling its callback function.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoOneShotSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoOneShotSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoOneShotSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
 <h2>SEE ALSO</h2>
<p><b>SoIdleSensor, SoDelayQueueSensor</b></p>
