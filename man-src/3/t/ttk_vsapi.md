---
title: "ttk_vsapi(3)"
name: "ttk_vsapi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_vsapi/"
description: "ttk_vsapi – Define a Microsoft Visual Styles element"
---

<p>ttk_vsapi – Define a Microsoft Visual Styles element</p> <h2>SYNOPSIS</h2>
<p>ttk::style element create name vsapi className partId ?stateMap? ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>vsapi</b> element factory creates a new element in the current theme whose visual appearance is drawn using the Microsoft Visual Styles API which is used in ttk for the MS-Windows native styles. This factory permits any of the Visual Styles parts to be declared as Ttk elements that can then be included in a style layout to modify the appearance of Ttk widgets.</p>
<p><i>className</i> and <i>partId</i> are required parameters and specify the Visual Styles class and part as given in the Microsoft documentation. The <i>stateMap</i> may be provided to map Ttk states to Visual Styles API states (see <b>STATE MAP</b>).</p> <h2>OPTIONS</h2>
<p>Valid <i>options</i> are:</p>
<dl> 
<dt><b>-padding </b><i>padding</i></dt> 
<dd>Specify the element's interior padding. <i>padding</i> is a list of up to four integers specifying the left, top, right and bottom padding quantities respectively. If fewer than four elements are specified, <i>bottom</i> defaults to <i>top</i>, <i>right</i> defaults to <i>left</i>, and <i>top</i> defaults to <i>left</i>. In other words, a list of three numbers specify the left, vertical, and right padding; a list of two numbers specify the horizontal and the vertical padding; a single number specifies the same padding all the way around the widget. This option may not be mixed with any other options.</dd> 
<dt><b>-margins </b><i>padding</i></dt> 
<dd>Specifies the elements exterior padding. <i>padding</i> is a list of up to four integers specifying the left, top, right and bottom padding quantities respectively. This option may not be mixed with any other options.</dd> 
<dt><b>-width </b><i>width</i></dt> 
<dd>Specifies the height for the element. If this option is set then the Visual Styles API will not be queried for the recommended size or the part. If this option is set then <b>-height</b> should also be set. The <b>-width</b> and <b>-height</b> options cannot be mixed with the <b>-padding</b> or <b>-margins</b> options.</dd> 
<dt><b>-height </b><i>height</i></dt> 
<dd>Specifies the height of the element. See the comments for <b>-width</b>.</dd>
</dl> <h2>STATE MAP</h2>
<p>The <i>stateMap</i> parameter is a list of ttk states and the corresponding Visual Styles API state value. This permits the element appearance to respond to changes in the widget state such as becoming active or being pressed. The list should be as described for the <b>ttk::style map</b> command but note that the last pair in the list should be the default state and is typically an empty list and 1. Unfortunately all the Visual Styles parts have different state values and these must be looked up either in the Microsoft documentation or more likely in the header files. The original header to use was <i>tmschema.h</i>, but in more recent versions of the Windows Development Kit this is <i>vssym32.h</i>.</p>
<p>If no <i>stateMap</i> parameter is given there is an implicit default map of {{} 1}</p> <h2>EXAMPLE</h2>
<p>Create a correctly themed close button by changing the layout of a <b>ttk::button</b>(3tk). This uses the WINDOW part WP_SMALLCLOSEBUTTON and as documented the states CBS_DISABLED, CBS_HOT, CBS_NORMAL and CBS_PUSHED are mapped from ttk states.</p> <pre>ttk::style element create smallclose <b>vsapi</b> WINDOW 19 \
    {disabled 4 pressed 3 active 2 {} 1}
ttk::style layout CloseButton {CloseButton.smallclose -sticky news}
pack [ttk::button .close -style CloseButton]</pre> <p>Change the appearance of a <b>ttk::checkbutton</b>(3tk) to use the Explorer pin part EBP_HEADERPIN.</p> <pre>ttk::style element create pin <b>vsapi</b> EXPLORERBAR 3 {
    {pressed !selected} 3
    {active !selected} 2
    {pressed selected} 6
    {active selected} 5
    {selected} 4
    {} 1
}
ttk::style layout Explorer.Pin {Explorer.Pin.pin -sticky news}
pack [ttk::checkbutton .pin -style Explorer.Pin]</pre> <h2>SEE ALSO</h2>
<p>ttk::intro(3tk), ttk::widget(3tk), ttk::style(3tk), ttk_image(3tk)</p> <h2>KEYWORDS</h2>
<p>style, theme, appearance, windows</p>
