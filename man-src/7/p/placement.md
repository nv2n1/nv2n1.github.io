---
title: "Placement(7)"
name: "placement"
section: "7"
letter: "p"
url: "/docs/linux/man/7-placement/"
description: "Placement – AfterStep supports several different window placement policies. Some of them designed to fill free space, and some allowing for windows to be placed on top of others."
---

<p><b>Placement</b> - AfterStep supports several different window placement policies. Some of them designed to fill free space, and some allowing for windows to be placed on top of others.</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Cascade</dt> 
<dd> <p>Windows will be placed in cascading order.</p>   </dd> 
<dt>Manual</dt> 
<dd> <p>Windows must be placed manually.</p>   </dd> 
<dt>RandomPlacement</dt> 
<dd> <p>Windows will be placed randomply, in space unobstructed by windows that have AvoidCover attribute set.</p>   </dd> 
<dt>SmartPlacement</dt> 
<dd> <p>Most suitable free space area will be chosen to place window in. If no such area is found of sufficient size - window will be placed using secondary placement strategy, or manually, if no secondary strategy is specified.</p>   </dd> 
<dt>Tile</dt> 
<dd> <p>Windows will be tiled in free space. If no space of suitable size is found, then secondary placement strategy is engaged, or window will have to be placed manually. This is similar to SmartPlacement, except that suitable space is chosen following direction left-to-right, top-to-bottom, instead of looking for space, most fitting the window size (the way SmartPlacement works).</p>      </dd>
</dl>
