---
title: "SoDataSensor(3)"
name: "sodatasensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodatasensor/"
description: "SoDataSensor – abstract base class for sensors attached to parts of a scene"
---

<p>SoDataSensor – abstract base class for sensors attached to parts of a scene</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor &gt; SoDataSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoDataSensor.h&gt;</code></pre><p>Methods from class SoDataSensor:</p><p>void setDeleteCallback(SoSensorCB *function, void *data) SoNode * getTriggerNode() const SoField * getTriggerField() const SoPath * getTriggerPath() const void setTriggerPathFlag(SbBool flag) SbBool getTriggerPathFlag() const</p><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Data sensors detect changes to scene graph objects (paths, nodes, or fields) and trigger their callback function when the object changes.</p>
<p>Data sensors provide a delete callback that is called just before the object the data sensor is attached to is deleted; note that the callback should not attempt to modify the object in any way, or core dumps may result.</p>
<p>Priority zero data sensors also provide methods that can be called in the callback function to determine exactly which node, field, or path caused the sensor to be triggered.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setDeleteCallback</b><b>(SoSensorCB *function, void *data)</b> <br/> <br/> Sets a callback that will be called when the object the sensor is sensing is deleted.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getTriggerNode</b><b>() const</b> <br/> <br/> <b>SoField *	</b><b></b><b>getTriggerField</b><b>() const</b> <br/> <br/> If this is a priority 0 data sensor, returns the node/field that was modified that caused this sensor to trigger. Returns NULL if the sensor was not triggered because a node/field changed (for example, if <b>schedule()</b> is called on the sensor) or if this sensor is not a priority 0 sensor. Note that because one change to the scene graph may cause multiple nodes or fields to be modified (because of field-to-field connections), the node or field returned may not be the only one that changed.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>getTriggerPath</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>setTriggerPathFlag</b><b>(SbBool flag)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getTriggerPathFlag</b><b>() const</b> <br/> <br/> If this is a priority 0 data sensor, returns a path to the node that caused this sensor to trigger. Because recreating the path to the node that changed is relatively expensive, <b>setTriggerPathFlag(TRUE)</b> must be called before the sensor is scheduled. If it is not called, or if the sensor wasn't triggered because a node changed, this returns NULL. NULL is also returned if this is not a priority 0 sensor.</p>
 <h2>SEE ALSO</h2>
<p><b>SoNodeSensor, SoPathSensor, SoFieldSensor, SoDelayQueueSensor</b></p>
