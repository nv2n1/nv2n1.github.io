---
title: "MyBackground(7)"
name: "mybackground"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mybackground/"
description: "MyBackground – details how background is to be rendered"
---

<p><b>MyBackground</b> - details how background is to be rendered</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Align <i>[type]</i> </dt> 
<dd> <p>it will align resulting image according to type. Possible values are : 1: - align to the right of the screen</p> <p>2: - align to the bottom of the screen</p> <p>3: - align to the bottom-right of the screen</p> <p>0 or 4: - align to the center of the screen This option works only in conjunction with the following Pad option.</p>    </dd> 
<dt>Cut <i>&quot;geometry&quot;</i> </dt> 
<dd> <p>will cut piece with specified geometry from the source image.</p>   </dd> 
<dt>MyBackground <i>&quot;background_name&quot;</i> </dt> 
 
<dt>background_option</dt> 
 
<dt>~MyBackground</dt> 
<dd> <p>Specifies the beginning of a background definition. The background can be referred to later by background_name. ~MyBackground ends a root background definition.</p>   </dd> 
<dt>Pad <i>[type color]</i> </dt> 
<dd> <p>will pad image if it is smaller then screen with specified color. Possible type values are :</p> <p>1: - pad horizontally and tile vertically</p> <p>2: - pad vertically and tile horizontally</p> <p>3: - pad both vertically and horizontally to make the image the size of the screen.</p>   </dd> 
<dt>Scale <i>[geometry]</i> </dt> 
<dd> <p>scale image to specified geometry. If geometry is omitted the image will be scaled to the screen size.</p>   </dd> 
<dt>Tint <i>color</i> </dt> 
 
<dt>Use <i>type</i> <i>&quot;data&quot;</i> </dt> 
<dd> <p>Specifies what to use as the root background. Possible type values are :</p> <p>0: load image from the file. In that case &quot;data&quot; should specify filename.</p> <p>1: Use MyStyle definition to fill root. In that case &quot;data&quot; should specify one of the MyStyle names defined in your look file.</p> <p>2: Use external application to set root background. &quot;data&quot; should specify command line options to this external app. If you wish to use another application to display the root background, you need to set the &quot;--with-imageloader&quot; flag to use that application then recompile AfterStep.)</p> <p>Note: remaining Background options are valid only for type of 0 !!!</p> <p>The remaining options will perform transformations on the source image, in this order:</p>  </dd> 
<dt>Cut-&gt;Tint-&gt;Scale-&gt;Align-&gt;Pad.</dt> 

</dl>
