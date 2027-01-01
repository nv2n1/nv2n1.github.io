---
title: "SoSensor(3)"
name: "sosensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosensor/"
description: "SoSensor – abstract base class for Inventor sensors"
---

<p>SoSensor – abstract base class for Inventor sensors</p> <h2>INHERITS FROM</h2>
<p>SoSensor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/sensors/SoSensor.h&gt;
typedef void SoSensorCB(void *data, SoSensor *sensor)</code></pre><p>Methods from class SoSensor:</p><p>void setFunction(SoSensorCB *callbackFunction) SoSensorCB * getFunction() const void setData(void *callbackData) void * getData() const</p><h2>DESCRIPTION</h2>
<p>Sensors detect changes either to time or to Inventor objects in a scene graph, and call a user-defined callback function. Sensors are <i>scheduled</i> when the thing they are attached to changes, and sometime after they are scheduled they are <i>triggered</i>, calling the user's callback function.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setFunction</b><b>(SoSensorCB *callbackFunction)</b> <br/> <br/> Sets the callback function that is called when the sensor is triggered. The function must take two arguments — user-supplied callback data (of type void *) and a pointer to the sensor that is triggering the function (of type SoSensor *).</p>
<p> <br/> <br/> <b>SoSensorCB *	</b><b></b><b>getFunction</b><b>() const</b> <br/> <br/> Returns the callback function that will be called when the sensor is triggered.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setData</b><b>(void *callbackData)</b> <br/> <br/> Sets the callback data passed to the callback function.</p>
<p> <br/> <br/> <b>void *	</b><b></b><b>getData</b><b>() const</b> <br/> <br/> Returns the user-supplied pointer that will be passed to the callback function.</p>
 <h2>SEE ALSO</h2>
<p><b>SoAlarmSensor, SoDataSensor, SoFieldSensor, SoIdleSensor, SoNodeSensor, SoPathSensor, SoSensorManager</b></p>
