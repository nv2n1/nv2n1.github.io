---
title: "Gravity(7)"
name: "gravity"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gravity/"
description: "Gravity – Afterstep Gravity"
---

<p><b>Gravity</b> - Afterstep Gravity</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Center</dt> 
<dd> <p>when window decorations are added to client window - window is moved so that center of the resulting framed window will be in the same location as the center of mapped client window without decorations.</p>   </dd> 
<dt>East</dt> 
<dd> <p>Decorated window is moved so that its right side is located at same position as right side of undecorated client window.</p>   </dd> 
<dt>North</dt> 
<dd> <p>Decorated window is moved so that its top side is located at same position as top side of undecorated client window.</p>   </dd> 
<dt>NorthEast</dt> 
<dd> <p>Decorated window is moved so that its right-top corner is located at same position as right-top corner of undecorated client window.</p>   </dd> 
<dt>NorthWest</dt> 
<dd> <p>Decorated window is moved so that its left-top corner is located at same position as left-top corner of undecorated client window.</p>   </dd> 
<dt>South</dt> 
<dd> <p>Decorated window is moved so that its bottom side is located at same position as bottom side of undecorated client window.</p>   </dd> 
<dt>SouthEast</dt> 
<dd> <p>Decorated window is moved so that its right-bottom corner is located at same position as right-bottom corner of undecorated client window.</p>   </dd> 
<dt>SouthWest</dt> 
<dd> <p>Decorated window is moved so that its left-bottom corner is located at same position as left-bottom corner of undecorated client window.</p>   </dd> 
<dt>Static</dt> 
<dd> <p>when window decorations are added to client window - frame window is moved so that client window remains in exact position it was mapped at.</p>   </dd> 
<dt>West</dt> 
<dd> <p>Decorated window is moved so that its left side is located at same position as left side of undecorated client window.</p>   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>When client window is mapped on screen - Window Manager draws some frame decorations around it, such as Titlebar, resize handles, etc. As such decorations take additional space, it is nesseccary to specify if resulting larger window should be moved on screen in any particular direction in order to compensate for discrepancy in size. This is determined by Gravity hint.</p>
<p>Usually Gravity is set by client itself, depending on geometry specified by the user. For example geometry -10+100 will set gravity to NorthEast, while +10+100 will set gravity to NorthWest. Sometimes this gravity setting requested by application is incorrect though, due to longstanding tradition of misinterpretation of its meaning. In this cases it may be desired to override gravity. AfterStep users can accomplish that using database file, and definig new Style for specific application with Gravity attribute set. For example it is recommended to set gravity of popular image viewver XV to be Static, as it tends to move self assuming that it knows everything.</p>
<p>Below are the list of possible gravity values with explanation of its meaning.</p>
