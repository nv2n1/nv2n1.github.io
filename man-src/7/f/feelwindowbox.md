---
title: "FeelWindowBox(7)"
name: "feelwindowbox"
section: "7"
letter: "f"
url: "/docs/linux/man/7-feelwindowbox/"
description: "FeelWindowBox – defines placement policy for certain type of windows, based on desk, window attributes, window size, etc. Useful for xinerama configurations, where windows should not be placed in between screens."
---

<p><b>FeelWindowBox</b> - defines placement policy for certain type of windows, based on desk, window attributes, window size, etc. Useful for xinerama configurations, where windows should not be placed in between screens.</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Area <i>WxH+X+Y</i> </dt> 
<dd> <p>This defines the confining region of a WindowBox.</p>   </dd> 
<dt>Desk <i>desk</i> </dt> 
<dd> <p>Limits the effects of this WindowBox to the specified desk.</p>   </dd> 
<dt>FirstTry <i>SmartPlacement|RandomPlacement|Tile</i> </dt> 
<dd> <p>strategy to use while placing window. The FirstTry strategy will attempt to place window in empty space only.</p> <p>See Also: Window Placement types for further details.</p>   </dd> 
<dt>MaxHeight <i>height</i> </dt> 
<dd> <p>places restrains on what size window could be placed in this area.</p>   </dd> 
<dt>MaxLayer <i>max_layer</i> </dt> 
<dd> <p>Limits effects of the WindowBox to windows with layer value that falls in range.</p>   </dd> 
<dt>MaxWidth <i>width</i> </dt> 
<dd> <p>Places restrains on what size window could be placed in this area.</p>   </dd> 
<dt>MinHeight <i>height</i> </dt> 
<dd> <p>places restrains on what size window could be placed in this area.</p>   </dd> 
<dt>MinLayer <i>min_layer</i> </dt> 
<dd> <p>limits the effects of the WindowBox to windows with layer value that falls in range.</p>   </dd> 
<dt>MinWidth <i>width</i> </dt> 
<dd> <p>places restrains on what size window could be placed in this area.</p>   </dd> 
<dt>ReverseOrder</dt> 
<dd> <p>This will reverse order in which Cascade and Tile strategies are applied, making it Right-to-left, bottom-to-top.</p>   </dd> 
<dt>ReverseOrderHorizontal</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>ReverseOrderVertical</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>ThenTry <i>RandomPlacement|Cascade|Manual</i> </dt> 
<dd> <p>backup strategy to use when there is no suitable empty space.</p> <p>See Also: Window Placement types for further details.</p>   </dd> 
<dt>VerticalPriority</dt> 
<dd> <p>Cascading and Tiling will be done in Vertical direction first.</p>   </dd> 
<dt>Virtual</dt> 
<dd> <p>Defines that area is in virtual coordinates.</p>   </dd> 
<dt>WindowBox <i>&quot;windowbox_name&quot;</i> </dt> 
<dd> <p>Starts a WindowBox definition. ~WindowBox ends it.</p>   </dd> 
<dt>XSpacing</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>YSpacing</dt> 
<dd> <p>FIXME: add proper description here.</p>  <p>This is a whole new thing to allow better window placement policy :</p> <p> <br/> WindowBox &quot;some_name&quot; <br/> Area WxH+X+Y <br/> Virtual <br/> MinWidth width <br/> MinHeight height <br/> MaxWidth width <br/> MaxHeight height <br/> FirstTry SmartPlacement|RandomPlacement|Tile <br/> ThenTry RandomPlacement|Cascade|Manual <br/> VerticalPriority <br/> ReverseOrder <br/> Desk desk <br/> MinLayer min_layer <br/> MaxLayer max_layer ~WindowBox</p> <p>Note that old SmartPlacement/RandomPlacement has been coopted to be used for Default windowbox.</p>    </dd>
</dl>
