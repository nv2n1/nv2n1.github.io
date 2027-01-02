---
title: "Markdent::Manual(3)"
name: "markdent-manual"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-manual/"
description: "Markdent::Manual – Using and Extending Markdent"
---

<p>Markdent::Manual – Using and Extending Markdent</p> <h2>DESCRIPTION</h2>
<p>Markdent is an event-driven parser toolkit for Markdown. That's a mouthful, so let's go through that piece by piece, starting at the end.</p>
<p>Markdown is a wiki-esque plain text markup format that is easy to read and easy to write. It draws inspiration from how people have communicated in plain text email for a long time. For example, some text like &quot;*really*&quot; is parsed as emphasis around the word &quot;really&quot;.</p>
<p>Existing Markdown tools in Perl (and in most other languages) are only able to convert Markdown directly to HTML. They are not really parsers, they're combined parser/converters. This is problematic if you want to do something with the document besides turn it into HTML. Maybe you'd like to parse it and cache an intermediate representation. Maybe you want to turn into markup-free text. Maybe you want to pull out just the links.</p>
<p>With Markdent, you can do any and all of those things (and you can turn Markdown into HTML too).</p>
<p>An event-driven parser like Markdown generates a <i>sequence of events</i> as the result of parsing a document. If you're familiar with the SAX API, that is another event-driven parser API.</p>
<p>With Markdent, these events can be things like &quot;StartEmphasis&quot;, &quot;StartLink&quot;, &quot;EndCode&quot;, &quot;Text&quot;, etc.</p>
<p>The parser feeds these events into a handler, and the handler can decide what to do with them. By decoupling parsing from other tasks, it gives you great power in dealing with the parse results.</p>
<p>When I call Markdent a parser <i>toolkit</i>, that means it is designed to be part of a larger ecosystem. You can write your handlers, and you can even write your own parser dialects as roles.</p> <h2>HANDLERS</h2>
<p>A handler object receives events with the parser and does something with them. All handlers implement the Markdent::Role::Handler role, which simply requires a single method, &quot;$handler-&gt;handle_event($event)&quot;.</p>
<p>If you're writing your own handler, you may find it convenient to consume the Markdent::Role::EventsAsMethods role. This provides a handle_event() implementation that calls a different method for each type of event.</p>
<p>This is used by the Markdent::Handler::HTMLStream::Document and Markdent::Handler::HTMLStream::Fragment handlers, for example. Since it generates a different tag for each event, it makes sense to have one method per event which knows what tag to generate.</p>
<p>On the other hand, the CaptureEvents handler doesn't care what type of event it receives, it just stores it for later use. It only needs to implement a handle_event() method to do its job.</p> <h2>WHAT CAN YOU DO WITH MARKDENT?</h2>
<p>Markdent has a lot of parts, but you don't need to learn about all of them.</p>
<p>Here are some pointers for common tasks ...</p> <h3>Converting Markdown to HTML</h3>
<p>Take a look at the Markdent::Handler::HTMLStream::Document. This turns the event stream into a stream of HTML output. You can send the output to any filehandle. Open a filehandle to a scalar to capture the output in memory.</p>
<p>You can use Markdent::Handler::HTMLStream::Fragment if you don't want to generate a complete HTML document.</p> <h3>Cache Parse Results</h3>
<p>Use the Markdent::Handler::CaptureEvents handler to capture events for caching. You can then store the generated Markdent::CapturedEvents object using Storable.</p> <h3>Do Both</h3>
<p>Use the Markdent::Handler::Multiplexer handler to do more than one thing at a time with the event stream.</p> <h3>Write Your Own Handler</h3>
<p>Writing a handler is pretty easy. Take a look at any of the existing handler classes for ideas.</p> <h2>PARSER</h2>
<p>The core of the Markdent parser system is the Markdent::Parser module. This module doesn't actually do any parsing itself. Instead, it hooks together a block parser and a span parser, and lets the block parser start the real parsing process.</p>
<p>Markdent divides parsing into blocks and spans. The block parser looks for block-level constructs like paragraphs, lists, blockquotes, etc. For most of these constructs, it passes the contents of the block on to the span parser. The span parser looks for things like strong and emphasis markup, links, HTML entities, and so on.</p>
<p>Separating these two makes creating a Markdown dialect a bit easier, as you may find yourself just needing to alter the behavior of just the block <i>or</i> the span parser.</p>
<p>For example, the Theory dialect shipped with this distribution is mostly implemented as a role applied to the Standard dialect's block parser.</p>
<p>See the Theory dialect for an example of how to modify the core Markdown dialect.</p> <h2>WHAT DOES THE NAME MEAN?</h2>
<p>It's a combination of &quot;Markdown&quot; and &quot;event&quot;.</p>
