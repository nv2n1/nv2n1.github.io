---
title: "Kephra::CommandList(3)"
name: "kephra-commandlist"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kephra-commandlist/"
description: "Kephra::API::CommandList – external API for user callable functions"
---

<p>Kephra::API::CommandList – external API for user callable functions</p> <h2>DESCRIPTION</h2>
<p>The CommandList is a dynamically changeable list, that contains all the function calls for every menu item, toolbar button and most other widget items. It holds also label, help text, key binding, icon and more for each command. All these properties have to be changed globally here in a clean way. These commands where used by different gui elements, that allows menu and toolbar definitions to be very compact, readable and and easy changeable.</p>
<p>Names of commands contain dashes as separator of namespaces.</p> <h2>SPECIFICATION</h2>
<p>CommandlistItem</p>
<ul> <li>ID - unique identifier, hashkey, following hash is its value</li> <li>call - CODEREF : actual action, performed when this command is called</li> <li>sub - string : name of the called routine</li> <li>enable - CODEREF : returns enable status (0 for disable)</li> <li>enable_event - string : API::EventTable ID when to check to en/disable</li> <li>state - CODEREF : that returns state value (for switches)</li> <li>state_event - string : API::EventTable ID when to check is state changed</li> <li>label - string : descriptive name</li> <li>help - string : short help sentence</li> <li>key - string : label of key binding</li> <li>keycode - numeric keycode</li> <li>icon - Wx::Bitmap</li>
</ul>
