---
title: "qos(7)"
name: "qos"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qos/"
description: "qos – Quality of Service specification"
---

<p>qos – Quality of Service specification</p> <h2>DESCRIPTION</h2>
<p>The <b>text2qos</b> and <b>qos2text</b> functions use the format described in this man page. Because all standard ATM tools on Linux use those functions to convert to or from the textual representation of QOS specifications, they expect them in the same format too.</p>
<p>The most fundamental parameters are the <i>traffic class</i> and the <i>AAL (ATM Adaption Layer) type</i>. If the connection is bi-directional, both directions have the same traffic class and the same AAL type. The traffic class and the AAL type are the first elements (in any order) in a QOS specification. The traffic class is the only required element. If the AAL type is omitted, the application will provide a default value. The following traffic classes are recognized:</p>
<dl> 
<dt><b>ubr</b></dt> 
<dd>Unassigned Bit Rate</dd> 
<dt><b>cbr</b></dt> 
<dd>Constant Bit Rate</dd> 
<dt><b>abr</b></dt> 
<dd>Available Bit Rate</dd>
</dl>
<p>The following AAL types are recognized:</p>
<dl> 
<dt><b>aal0</b></dt> 
<dd>(&quot;raw ATM&quot;)</dd> 
<dt><b>aal5</b></dt> 

</dl>
<p>If both, the traffic class and the AAL type are specified, they are separated by a comma.</p>
<p>If more parameters are supplied, the traffic class and AAL type must be followed by a colon. Traffic parameters can be specified independently for the transmit and the receive direction. Their parameter lists are prefixed with <b>tx:</b> and <b>rx:</b>, respectively. If both parameter lists are present, the <b>tx:</b> list must precede the <b>rx:</b> list. If a parameter is equal for both directions, it can be placed in a common parameter list (without prefix). The general format is as follows:</p>
<p><i>class_and_aal</i><b>:</b><i>common_list</i><b>,tx:</b><i>list</i><b>,rx:</b><i>list</i><b></b></p>
<p>Each list consists of elements specifying a parameter. Elements can appear in any order and they are separated with commas. The following elements are recognized:</p>
<dl> 
<dt><b>pcr=</b><i>rate</i><b></b></dt> 
<dd>is a synonym for <b>max_pcr=</b><i>rate</i><b></b></dd> 
<dt><b>max_pcr=</b><i>rate</i><b></b></dt> 
<dd>The upper limit for the peak cell rate to assign. If omitted, any rate up to link speed may be chosen.</dd> 
<dt><b>min_pcr=</b><i>rate</i><b></b></dt> 
<dd>The lower limit for the peak cell rate to assign. If omitted, any rate above zero can be chosen.</dd> 
<dt><b>sdu=</b><i>size</i><b></b></dt> 
<dd>is a synonym for <b>max_sdu=</b><i>size</i><b></b></dd> 
<dt><b>max_sdu=</b><i>size</i><b></b></dt> 
<dd>The size of the largest packet that may be sent or received. If omitted, a context-dependent default value is used.</dd>
</dl>
<p>Values are specified as follows:</p>
<dl> 
<dt><i>rate</i></dt> 
<dd>The (decimal) rate, optionally followed by a unit. The unit may be prefixed with one of the multipliers <b>k</b>, <b>M</b>, or <b>G</b>, meaning 1'000, 1'000'000, or 1'000'000'000, respectively. The units <b>cps</b> (cells per second) and <b>bps</b> (bits per second) are recognized. If multiplier and unit are omitted, cells per second are assumed. Note that the rate is always converted to cells per second, so rounding errors may occur when specifying the rate in bits per second. Rates measured in bits per second are considered to be user data rates, i.e. one cell corresponds to 384 bits. The rate can be a fractional value, e.g. <b>1.3Mbps</b>. It is an error to specify only a multiplier without a unit. Link speed can be indicated by using the keyword <b>max</b> as the rate.</dd> 
<dt><i>size</i></dt> 
<dd>The (decimal) number of bytes.</dd>
</dl>
<p>The <b>tx:</b> or <b>rx:</b> lists may also just contain the single element <b>none</b>, which indicates that the corresponding direction is not used. It is an error to specify <b>none</b> for both direction.</p>
<p>Note that commas must never follow colons or other commas. Also, whitespace is not allowed inside a QOS specification. QOS specifications are case-insensitive.</p> <h2>EXAMPLES</h2>
<p>Each of the following lines contains a valid QOS specification:</p>
<pre>  ubr
  ubr:pcr=100kbps
  cbr,aal0:pcr=64kbps
  CBR:max_pcr=11Mbps,min_pcr=10mbps,sdu=8192
  aal5,ubr:tx:none
  cbr:tx:pcr=30000,rx:none

</pre>
<p>The following specificiations are equivalent:</p>
<pre>  CBR,AAL5:PCR=48Mbps
  cbr,aal5:max_pcr=125000
  cbr,aal5:tx:pcr=125kcps,rx:pcr=125kcps

</pre> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL LRC/ICA &lt;werner.almesberger@epfl.ch&gt;</p>
