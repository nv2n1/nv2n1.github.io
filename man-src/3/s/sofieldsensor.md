---
title: "SoFieldSensor(3)"
name: "sofieldsensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofieldsensor/"
description: "SoFieldSensor – sensor class that can be attached to Inventor fields"
---

<p>SoFieldSensor – sensor class that can be attached to Inventor fields</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor &gt; SoDataSensor &gt; SoFieldSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoFieldSensor.h&gt;</code></pre><p>Methods from class SoFieldSensor:</p><p>SoFieldSensor() SoFieldSensor(SoSensorCB *func, void *data) ~SoFieldSensor() void attach(SoField *field) void detach() SoField * getAttachedField() const</p><p>Methods from class SoDataSensor:</p><p>void setDeleteCallback(SoSensorCB *function, void *data) SoNode * getTriggerNode() const SoField * getTriggerField() const SoPath * getTriggerPath() const void setTriggerPathFlag(SbBool flag) SbBool getTriggerPathFlag() const</p><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Field sensors detect changes to fields, calling a callback function whenever the field changes. The field may be part of a node, an input of an engine, or a global field.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoFieldSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoFieldSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoFieldSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>attach</b><b>(SoField *field)</b> <br/> <br/> <b>void	</b><b></b><b>detach</b><b>()</b> <br/> <br/> <b>SoField *	</b><b></b><b>getAttachedField</b><b>() const</b> <br/> <br/> The <b>attach()</b> method makes this sensor detect changes to the given field. The <b>detach()</b> method unschedules this sensor (if it is scheduled) and makes it ignore changes to the scene graph. The <b>getAttachedField()</b> method returns the field that this sensor is sensing, or NULL if it is not attached to any field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoNodeSensor, SoPathSensor, SoDataSensor</b></p>
