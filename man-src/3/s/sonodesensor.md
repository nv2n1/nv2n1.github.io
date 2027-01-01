---
title: "SoNodeSensor(3)"
name: "sonodesensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonodesensor/"
description: "SoNodeSensor – sensor class that can be attached to Inventor nodes"
---

<p>SoNodeSensor – sensor class that can be attached to Inventor nodes</p> <h2>INHERITS FROM</h2>
<p>SoSensor &gt; SoDelayQueueSensor &gt; SoDataSensor &gt; SoNodeSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoNodeSensor.h&gt;</code></pre><p>Methods from class SoNodeSensor:</p><p>SoNodeSensor() SoNodeSensor(SoSensorCB *func, void *data) ~SoNodeSensor() void attach(SoNode *node) void detach() SoNode * getAttachedNode() const</p><p>Methods from class SoDataSensor:</p><p>void setDeleteCallback(SoSensorCB *function, void *data) SoNode * getTriggerNode() const SoField * getTriggerField() const SoPath * getTriggerPath() const void setTriggerPathFlag(SbBool flag) SbBool getTriggerPathFlag() const</p><p>Methods from class SoDelayQueueSensor:</p><pre><code>void setPriority(uint32_t pri)
uint32_t getPriority()
static uint32_t getDefaultPriority()
virtual void schedule()
virtual void unschedule()
virtual SbBool isScheduled()</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Node sensors detect changes to nodes, calling a callback function whenever any field of the node or, if the node is a group node, any children of the node change.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoNodeSensor</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SoNodeSensor</b><b>(SoSensorCB *func, void *data)</b> <br/> <br/> Creation methods. The second method takes the callback function and data to be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoNodeSensor</b><b>()</b> <br/> <br/> Destroys the sensor, freeing up any memory associated with it after unscheduling it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>attach</b><b>(SoNode *node)</b> <br/> <br/> <b>void	</b><b></b><b>detach</b><b>()</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getAttachedNode</b><b>() const</b> <br/> <br/> The <b>attach()</b> method makes this sensor detect changes to the given node. The <b>detach()</b> method unschedules this sensor (if it is scheduled) and makes it ignore changes to the scene graph. The <b>getAttachedNode()</b> method returns the node that this sensor is sensing, or NULL if it is not attached to any node.</p>
 <h2>SEE ALSO</h2>
<p><b>SoFieldSensor, SoPathSensor, SoDataSensor</b></p>
