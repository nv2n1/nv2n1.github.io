---
title: "Kephra::EventTable(3)"
name: "kephra-eventtable"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kephra-eventtable/"
description: "Kephra::API::EventTable – API to internal events"
---

<p>Kephra::API::EventTable – API to internal events</p> <h2>DESCRIPTION</h2>
<p>Every routine can subscribe a callback to any event that will than triggered when that event takes place. Also extensions (plugins) can do that. Event ID can also be triggered to simulate application events. Some function do freeze events to speed up certain repeating actions (don't forget to thaw after that). Callbacks can also sanely removed, if no longer needed.</p>
<p>Names of Events contain dots as separator of of namespaces.</p> <h2>SPECIFICATION</h2> <h3>add_call</h3>
<ul> <li>EvenID</li> <li>CallbackID <p>for removing that callback. Must be unique in for this event.</p> </li> <li>Callback <p>a Coderef.</p> </li> <li>Owner <p>for removing all callbacks of that owner.</p> </li>
</ul> <h2>List of all Events</h2>
<ul> <li>menu.open</li> <li>editpanel.focus</li> <li>document.text.select</li> <li>document.text.change</li> <li>document.savepoint</li> <li>document.list</li> <li>caret.move</li> <li>app.close</li>
</ul>
