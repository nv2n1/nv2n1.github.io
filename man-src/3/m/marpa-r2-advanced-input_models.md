---
title: "Marpa::R2::Advanced::Input_Models(3)"
name: "marpa-r2-advanced-input_models"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-advanced-input_models/"
description: "Marpa::R2::Advanced::Input_Models – Alternative input models"
---

<p>Marpa::R2::Advanced::Input_Models – Alternative input models</p> <h2>About this document</h2>
<p>The alternative input models described in this document are an advanced technique. While you are starting out with Marpa, you probably want to ignore this document. If you are an experienced Marpa user, it is still safe to ignore this document, but you might find the possibilities it discusses interesting.</p>
<p>This document describes the input models at a conceptual, rather than an implementation level. The reader should be familiar with the recognizer's external scanning capability. A reader interested in implementation is assumed to be familiar with the methods described in &quot;Mutators for external scanning&quot; in Marpa::R2::Scanless::R,</p> <h2>Marpa has two different ideas of location</h2>
<p>In the other Marpa documentation, we have spoken of &quot;location&quot;, and assumed the standard input model. The locations actually in use by the methods described for the standard input model were Earley set ordinals. (An Earley set's ordinal is also its ID.)</p>
<p>Marpa actually has two different ideas of location -- Earley set ordinal and earleme. This is ignored in the other Marpa documents, and it can be, because they assume the standard input model. Use of the standard input model guarantees that earleme and Earley set ordinal will always be exactly the same.</p>
<p>This document introduces methods which make it possible (and in fact likely) that earleme and Earley set ordinal will differ. From here on, the reader will need to pay careful attention to the distinction.</p> <h2>What is an alternative input model?</h2>
<p>An alternative input model is anything that is not the default, token-stream model. More helpfully, Marpa allows variable-length tokens and ambiguous tokens, and an alternative input model is any input model which</p>
<ul> <li>Allows a token whose length is not exactly 1, or</li> <li>Allows locations which have more than one token.</li>
</ul>
<p>To do either of these things, a user must use external scanning and the recognizer'x external scanning methods. In particular, if an application is not directly using the recognizer's &quot;lexeme_read&quot; or &quot;lexeme_alternative&quot; method calls, that application is not using an alternative input method.</p>
<p>Many concepts, such as parsing location, parse exhaustion, and the end of parsing, are somewhat more complicated when alternative input models are involved. These concepts were explained in the main document for the recognizer on the assumption that the default input model was in use. This document revises those explanations as necessary to take into account the alternative input models.</p> <h2>Token streams</h2>
<p>Marpa's default input model is the traditional one -- a token stream. Token streams are very standard in parsing applications -- so much so that most texts do not take the trouble of defining the term. A <b>token stream</b> is input structured as a sequence of tokens, where each token occupies one location and every location has a token. In the token stream model, all tokens are of the same length.</p>
<p>Conventionally, all tokens are of length 1, and the token stream starts at location 0. Following this convention, the <i>N</i>th token would start at location <i>N-1</i> and end at location <i>N</i>. For example, the first token would start at location 0 and end at location 1. The second token would start at location 1 and end at location 2.</p> <h2>Earlemes</h2>
<p>For most parsers, position is location in a token stream. To deal with variable-length and overlapping tokens, Marpa needs a more flexible idea of location.</p>
<p>Marpa's tracks position in terms of <b>earlemes</b>. <b>Earlemes</b> are named after Jay Earley, the inventor of the first algorithm in Marpa's lineage. Every token has a start earleme and an end earleme.</p>
<p>The token stream model may also be called the token-per-earleme model. In the token stream model, token location and earleme location are exactly identical. More formally, in the token stream model, if the token location is <i>N</i>, then the earleme location is also <i>N</i>. If a user's application uses the token stream model, the user can ignore the existence of earlemes, and can think entirely in terms of tokens and their position in a token stream. Because of this, the main Marpa documents often speak simply of the &quot;location&quot; in the parse.</p> <h2>The furthest earleme</h2>
<p>The <b>furthest earleme</b> is the last earleme at which a token ends. In the default input model, the furthest earleme and the current earleme are always the same. As a result, in the default input model, the furthest earleme is not an important concept.</p>
<p>In alternative input models, tokens may be longer than 1 earleme, and the furthest earleme and the current earleme may be far apart. This becomes an issue when parsing is finished. Alternative input models use one or more calls to the recognizer's lexeme_complete() method to ensure that processing of input catches up to the furthest earleme.</p> <h2>The latest Earley set and latest earleme</h2>
<p>The <b>latest earleme</b> is the earleme location of the latest Earley set. In the default input model, the latest earleme is always the same as the current earleme.</p>
<p>In alternative input models, there may not be an Earley set at a given earleme location. When that is the case for the current earleme, then the latest Earley set is not at the current earleme, and the latest earleme and current earlemes are different.</p> <h2>Ambiguous lexing</h2>
<p>Marpa allows ambiguous tokens. Several Marpa tokens can start at a single parsing location. Ambiguous tokens can be of various lengths. Tokens can also overlap.</p>
<p><b>Potentially</b> <b>ambiguous lexing</b> occurs when more than one token starts at a single earleme. When potentially ambiguous lexing occurs, it becomes possible for there to be more than one sequence of tokens.</p>
<p>An <b>actual lexical ambiguity</b> only occurs if more than one of the potential token sequences is consistent with the grammar. If there is no actual lexical ambiguity, Marpa will use the only token choice that is consistent with the grammar.</p>
<p>When lexing is <b>actually ambiguous</b>, Marpa will use all the alternatives consistent with the grammar. When the lexing in a parse is actually ambiguous, the parse will be ambiguous. From the point of view of Marpa's semantics, ambiguities caused by lexing look the same as ambiguities caused by an ambiguous grammar.</p>
<p>In the standard terminology, if a grammar produces more than one parse tree for any input, then that grammar must be ambiguous. In Marpa this is not strictly true. In Marpa, if the input is ambiguous, even an unambiguous grammar can produce more than one parse.</p> <h2>Duplicate tokens</h2>
<p>A duplicate token is a token of the same type and the same length as another that was read at the same earleme. Duplicate tokens are impossible in the default, token-stream, model. This is because in the token-stream model only one token can be read at each earleme.</p>
<p>In alternative models, more than one token may be read at an earleme, and duplicates <b>are</b> possible. Marpa detects duplicate tokens and treats them as &quot;hard errors&quot; -- Marpa throws an exception when it sees a duplicate token. Marpa's assumption is that duplicate tokens indicate an error at the application level.</p>
<p>An application can retry input after a duplicate token, if it catches the exception. In the future, if recovery from duplicate tokens is found to be a useful technique, Marpa may provide an option to change its behavior, so that a soft failure is returned when there is a duplicate token.</p> <h2>Earlemes: the details</h2>
<p>While scanning, Marpa keeps track of the <b>current earleme</b>. Earlemes in a parse start at earleme 0 and increase numerically. The earleme immediately following earleme 0 is earleme 1, the earleme immediately following earleme 1 is earleme 2, and so on. The earleme immediately following earleme <i>N</i> is always earleme <i>N+1</i>.</p>
<p><b>Distance</b> in the earleme stream is what you would intuitively expect it to be. The distance between earleme <i>X</i> and earleme <i>Y</i> is the absolute value of the difference between <i>X</i> and <i>Y</i>, <i>|X-Y|</i>. The distance from earleme 3 to earleme 6, for example, is 3 earlemes.</p>
<p>Whenever a token is given to Marpa to be scanned, it starts at the current earleme. In addition to the type and value of the token, Marpa must be told the token's <b>length</b> in earlemes. The length of a Marpa token must be greater than zero.</p>
<p>This earleme length will become the distance from the start of the token to the end of the token. If the length of the token is <i>L</i>, and the current earleme is <i>C</i>, the end of the token will be at earleme <i>C+L</i>.</p> <h2>The character-per-earleme model</h2>
<p>Many different models of the relationship between tokens and earlemes are possible, but two are particularly important. One is the one-token-per-earleme model, which is the default, and which has already been described. The other is the one-character-per-earleme model.</p>
<p>In the one-character-per-earleme model, every character will be treated as being exactly one earleme in length. If a token is more than one character in length, that token will span earlemes. When the lexing is ambiguous, tokens may overlap.</p>
<p>When a one-character-per-earleme model of input is used, there may be many earlemes at which no tokens start. For example, in a straightforward character-per-earleme implementation of a grammar for a language that allows comments, no tokens will start at any earlemes which correspond to character locations inside a comment.</p> <h2>Other input models</h2>
<p>So far only the token-per-earleme and character-per-earleme models have seen any real use in Marpa programs. But other models are certainly possible. Using earlemes, you can structure your input in almost any way you like.</p>
<p>There are only three restrictions:</p>
<dl> 
<dt>1.</dt> 
<dd>Scanning always starts at earleme 0.</dd> 
<dt>2.</dt> 
<dd>All tokens starting at earleme <i>N</i> must be scanned before any tokens starting at earleme <i>N+1</i>. In other words, the tokens must be scanned in non-decreasing order by start earleme.</dd> 
<dt>3.</dt> 
<dd>Every token must have a length, in earlemes, which is greater than zero. In other words, token length can never be zero or negative.</dd>
</dl> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>
