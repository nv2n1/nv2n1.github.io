---
title: "Mock::Sub::Child(3)"
name: "mock-sub-child"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mock-sub-child/"
description: "Mock::Sub::Child – Provides for Mock::Sub"
---

<p>Mock::Sub::Child – Provides for Mock::Sub</p> <h2>METHODS</h2>
<p>Please refer to the &quot;Mock::Sub&quot; parent module for full documentation. The descriptions here are just a briefing.</p> <h3>new</h3>
<p>This method can only be called by the parent &quot;Mock::Sub&quot; module.</p> <h3>called</h3>
<p>Returns bool whether the mocked sub has been called yet.</p> <h3>called_count</h3>
<p>Returns an integer representing the number of times the mocked sub has been called.</p> <h3>called_with</h3>
<p>Returns a list of arguments the mocked sub was called with.</p> <h3>mock</h3>
<p>This method should only be called by the parent mock object. You shouldn't be calling this.</p> <h3>remock</h3>
<p>Re-mocks an unmocked sub back to the same subroutine it was originally mocked with.</p> <h3>mocked_state</h3>
<p>Returns bool whether the sub the object represents is currently mocked or not.</p> <h3>name</h3>
<p>Returns the name of the sub this object is mocking.</p> <h3>return_value</h3>
<p>Send in any values (list or scalar) that you want the mocked sub to return when called.</p> <h3>side_effect</h3>
<p>Send in a code reference with any actions you want the mocked sub to perform after it's been called.</p> <h3>reset</h3>
<p>Resets all state of the object back to default (does not unmock the sub).</p> <h3>unmock</h3>
<p>Restores original functionality of the mocked sub, and calls &quot;reset()&quot; on the object.</p>
