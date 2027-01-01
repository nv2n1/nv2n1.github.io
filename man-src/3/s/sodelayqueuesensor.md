---
title: "SoDelayQueueSensor(3)"
name: "sodelayqueuesensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodelayqueuesensor/"
description: "SoDelayQueueSensor – abstract base class for sensors not dependent on time"
---

<p>SoDelayQueueSensor – abstract base class for sensors not dependent on time</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoDelayQueueSensor.h&gt;</code></pre><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Delay queue sensors are separate from timer queue sensors (see <b>SoTimerQueueSensor</b>) and provide methods for setting the relative priorities of the sensors in the delay queue (sensors with higher priorities will be triggered first).</p>
<p>Sensors with non-zero priorities are added to the delay queue when scheduled, and are all processed once, in order, when the delay queue is processed, which normally happens as part of your program's main loop (see <b>SoXt::mainLoop()</b> or <b>SoDB::doSelect()</b>). Typically, the delay queue is processed whenever there are no events waiting to be distributed and there are no timer queue sensors waiting to be triggered. The delay queue also has a timeout to ensure that delay queue sensors are triggered even if there are always events or timer sensors waiting; see <b>SoDB::setDelaySensorTimeout()</b>.</p>
<p>Sensors with priority 0 are treated specially. Priority 0 sensors are triggered almost immediately after they are scheduled, before the program returns to the main loop. Priority 0 sensors are not necessarily triggered immediately when they are scheduled, however; if they are scheduled as part of the evaluation of a field connection network they may not be triggered until the evaluation of the network is complete. Also, if a priority 0 sensor is scheduled within the callback method of another priority 0 sensor, it will not be triggered until the callback method is complete (also note that if more than one priority 0 sensor is scheduled, the order in which they fire is undefined).</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setPriority</b><b>(uint32_t pri)</b> <br/> <br/> <b>uint32_t	</b><b></b><b>getPriority</b><b>()</b> <br/> <br/> Sets/gets the priority of the sensor. Priorities can be changed at any time; if the priority is changed to zero and it is already scheduled, the sensor is immediately triggered and removed from the queue.</p>
<p> <br/> <br/> <b>static uint32_t	</b><b></b><b>getDefaultPriority</b><b>()</b> <br/> <br/> Returns the default delay queue sensor priority, which is 100.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>schedule</b><b>()</b> <br/> <br/> If this sensor's priority is non-zero, adds this sensor to the list of delay queue sensors ready to be triggered. This is a way of making a sensor fire without changing the thing it is sensing.</p>
<p>Calling <b>schedule()</b> within the callback function causes the sensor to be called repeatedly. Because sensors are processed only once every time the delay queue is processed (even if they reschedule themselves), timers and events will still be processed. This should not be done with a priority zero sensor because an infinite loop will result.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>unschedule</b><b>()</b> <br/> <br/> If this sensor is scheduled, removes it from the delay queue so that it will not be triggered.</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>isScheduled</b><b>()</b> <br/> <br/> Returns TRUE if this sensor has been scheduled and is waiting in the delay queue to be triggered. Sensors are removed from the queue before their callback function is triggered.</p>
 <h2>SEE ALSO</h2>
<p><b>SoTimerQueueSensor, SoDataSensor, SoFieldSensor, SoIdleSensor, SoOneShotSensor, SoNodeSensor, SoPathSensor, SoSensorManager</b></p>
