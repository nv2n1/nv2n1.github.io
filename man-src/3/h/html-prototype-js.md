---
title: "HTML::Prototype::Js(3)"
name: "html-prototype-js"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-prototype-js/"
description: "HTML::Prototype::Js – prototype library, embedded in perl"
---

<p>HTML::Prototype::Js – prototype library, embedded in perl</p> <h2>SYNOPSIS</h2>
<pre><code>    our $prototype = do { package HTML::Prototype::Js; local $/; &lt;DATA&gt; };</code></pre><h2>DESCRIPTION</h2>
<p>This is the actual Prototype library embedded in a perl __DATA__ section, for easy inclusion in HTML::Prototype.</p> <h2>NEW SYNTAX</h2>
<p>The prototype library provides some functions and classes which effectively change the basic syntax of the JavaScript you write.</p>
<dl> 
<dt>$(element)</dt> 
<dd>This function takes an element / element list and gets all string elements using document.getElementbyId. This is probably one of the most common functions when using javascript for web development, so it will save you a lot of typing.</dd> 
<dt>Class</dt> 
<dd>This uses fucntion references to allow namespace-like Class structures in javascript.</dd> 
<dt>Object.extend</dt> 
<dd>Simple inheritance for javacsript. Will set all properties of the child in the parent.</dd> 
<dt>Function.bind</dt> 
<dd>Allow function refs to be full object method references, through the use of extend and apply</dd> 
<dt>Try.these</dt> 
<dd>Simple try/catch for a list of functions, will return the return value of the first that doesn't throw an exception.</dd> 
<dt>Array.push</dt> 
<dd>implement push for arrays. returns number of elements in result.</dd> 
<dt>Function.apply</dt> 
<dd>Call a function on a given object, using eval.</dd>
</dl> <h2>JS OBJECTS</h2>
<p>The Prototype library provides a number of classes you can use to improve interaction with the end user.</p>
<dl> 
<dt>Ajax</dt> 
<dd>Provides one useful function, getTransport. This function will return a XMLHttpRequest object suitable for your browser.</dd> 
<dt>Ajax.Base</dt> 
<dd>An abstract base class for the Ajax objects described below. Sets some common options for Ajax objects; <br/> <b>method:</b> http method, defaults to post. <br/> <b>asynchronous:</b> process in the background, true/false, defaults to true. <br/> <b>parameters:</b> extra parameters, defaults to blank.</dd> 
<dt>Ajax.Updater</dt> 
<dd>a subclass of Ajax.Base, this class uses Ajax.Request to populate a container in your web page. Takes container, url and Ajax.Base options as parameters.</dd> 
<dt>Ajax.Request</dt> 
<dd>This object represents a plain ajax request. It extends base to add a constructor, as well as some events to handle events. The constructor takes an url, as well as the options described in Ajax.Base. Currently handles the following events: <br/> 'Uninitialized', 'Loading', 'Loaded', 'Interactive', 'Complete'</dd> 
<dt>Effect.Appear</dt> 
<dd>Takes an element, and makes that element appear through a fade.</dd> 
<dt>Effect.ContentZoom</dt> 
<dd>Takes an element, and zooms the content of that element.</dd> 
<dt>Effect.Fade</dt> 
<dd>Takes an element, and makes that element fade out and disappear.</dd> 
<dt>Effect.Highlight</dt> 
<dd>Takes an element, and does a highlight of that element.</dd> 
<dt>Effect.Puff</dt> 
<dd>Takes an element, and makes that element &quot;blow up&quot; and disappear. (As in disappear in a puff of smoke).</dd> 
<dt>Effect.Scale</dt> 
<dd>Takes an element, and a size, in percent, and scales that element to the given size. If it's a div, the initial size will have to be given in EM. No such restrictions for pictures.</dd> 
<dt>Effect.Squish</dt> 
<dd>Takes an element, and shrinks that element until it disappears.</dd> 
<dt>Element</dt> 
<dd>A collection of functions related to basic elements. takes one or more elements. <br/> <b>toggle:</b> Toggles the element display style. <br/> <b>hide:</b> Turns off the element's display style. <br/> <b>show:</b> Turns on the element's display style. <br/> <b>remove:</b> Delete this element from the DOM. <br/> <b>getHeight:</b> Get the element height. <p>Also provides a convenience object, Toggle, with one method display which aliases to toggle, so you can call it as <br/> Toggle.display(element)</p> </dd> 
<dt>Field</dt> 
<dd>Adds some useful functions to HTML Fields with several elements: <br/> <b>clear:</b> remove all content. <br/> <b>focus:</b> Give the element focus. <br/> <b>present:</b> returns true if all arguments are filled in, false otherwise. <br/> <b>select(element):</b> Select the given element in a form. <br/> <b>activate(element):</b> give the selected element focus, and select it.</dd> 
<dt>Form</dt> 
<dd>Some useful utilies for HTML Forms. all of these take a form element as sole argument. <br/> <b>serialize:</b> returns a URL serialized version of a given form. <br/> <b>getElements:</b> returns all elements in the form. <br/> <b>disable:</b> blurs and disables every element in the form. <br/> <b>focusFirstElement:</b> Give first element in the form focus. <br/> <b>reset:</b> reset all form elements.</dd> 
<dt>Form.Element</dt> 
<dd>Some useful objects for Form Field Elements. These take an element as the sole argument. <br/> <b>serialize:</b> url encode the element for use in a URI string. <br/> <b>getValue:</b> returns the value of the given element.</dd> 
<dt>Form.Element.Observer</dt> 
 
<dt>Form.Element.Serializers</dt> 
<dd>Serializers for various element types. Takes the input element as argument. <br/> <b>input:</b> determines the element type, and chooses the right serializer. <br/> <b>inputSelector:</b> serialize checkbox/radio.</dd> 
<dt>Form.Element.Observer</dt> 
 
<dt>Insertion</dt> 
<dd>This can be used in place of a innerHTML, to insert the content into the dom.</dd> 
<dt>Insertion.Before</dt> 
<dd>Puts content before a given dom node.</dd> 
<dt>Insertion.Top</dt> 
<dd>Puts content at the top of a given dom node.</dd> 
<dt>Insertion.Bottom</dt> 
<dd>Puts content at the bottom of a given dom node.</dd> 
<dt>Insertion.After</dt> 
<dd>Puts content after a given dom node.</dd> 
<dt>PeriodicalExecuter</dt> 
<dd>This object takes two parameters, a reference to a callback function, and a frequency in seconds. It will execute the callback every &lt;frequency&gt; second.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::Prototype, Catalyst::Plugin::Prototype &lt;http://prototype.conio.net/&gt;</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot; Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p>
<p>Built around Prototype by Sam Stephenson. Much code is ported from Ruby on Rails javascript helpers.</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
