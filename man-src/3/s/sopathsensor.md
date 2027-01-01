---
title: "SoPathSensor(3)"
name: "sopathsensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopathsensor/"
description: "SoPathSensor – sensor class that can be attached to Inventor paths"
---

<p>SoPathSensor – sensor class that can be attached to Inventor paths</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor &gt; SoDataSensor &gt; SoPathSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoPathSensor.h&gt;</code></pre><p>Methods from class SoPathSensor:</p><p>SoPathSensor() SoPathSensor(SoSensorCB *func, void *data) ~SoPathSensor() void attach(SoPath *path) void detach() SoPath * getAttachedPath() const</p><p>Methods from class SoDataSensor:</p><p>void setDeleteCallback(SoSensorCB *function, void *data) SoNode * getTriggerNode() const SoField * getTriggerField() const SoPath * getTriggerPath() const void setTriggerPathFlag(SbBool flag) SbBool getTriggerPathFlag() const</p><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Path sensors detect changes to paths, calling a callback function whenever the path or any node in the path changes. The definition of &quot;in the path&quot; is the same as the definition used when applying an action to the path — any node that can possibly affect the node at the end of the path chain is considered in the path. See the <b>SoPath</b> manual page for more information on paths.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoPathSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoPathSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoPathSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>attach</b><b>(SoPath *path)</b> <br/> <br/> <b>void	</b><b></b><b>detach</b><b>()</b> <br/> <br/> <b>SoPath *	</b><b></b><b>getAttachedPath</b><b>() const</b> <br/> <br/> The <b>attach()</b> method makes this sensor detect changes to the given path. The <b>detach()</b> method unschedules this sensor (if it is scheduled) and makes it ignore changes to the scene graph. The <b>getAttachedPath()</b> method returns the path that this sensor is sensing, or NULL if it is not attached to any path.</p>
 <h2>SEE ALSO</h2>
<p><b>SoNodeSensor, SoPathSensor, SoDataSensor</b></p>
