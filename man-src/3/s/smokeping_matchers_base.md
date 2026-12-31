---
title: "smokeping_matchers_base(3)"
name: "smokeping_matchers_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_base/"
description: "Smokeping::matchers::base – Base Class for implementing SmokePing Matchers"
---

<p>Smokeping::matchers::base – Base Class for implementing SmokePing Matchers</p> <h2>OVERVIEW</h2>
<p>This is the base class for writing SmokePing matchers. Every matcher must inherit from the base class and provide it's own methods for the 'business' logic.</p>
<p>Note that the actual matchers must have at least one capital letter in their name, to differentiate them from the base class(es).</p> <h2>DESCRIPTION</h2>
<p>Every matcher must provide the following methods:</p> <h3>new</h3>
<p>The new method expects hash elements as an argument eg new({x=&gt;'\d+',y=&gt;'\d+'},x=&gt;1,y=&gt;2). The first part is a syntax rule for the arguments it should expect and the second part are the arguments itself. The first part will be supplied by the child class as it calls the parent method.</p> <h3>Length</h3>
<p>The Length method returns the number of values the matcher will expect from SmokePing. This method must be overridden by the children of the base class.</p> <h3>Desc</h3>
<p>Simply return the description of the function. This method must be overwritten by a children of the base class.</p> <h3>Test</h3>
<p>Run the matcher and return true or false. The Test method is called with a hash containing two arrays giving it access to both rtt and loss values.</p>

<pre>  my $data=shift;
  my @rtt = @{$data-&gt;{rtt}};
  my @loss = @{$data-&gt;{loss}};
</pre>
<p>The arrays are ordered from old to new.</p>

<pre>  @rdd[old..new]
</pre>
<p>There may be more than the expected number of elements in this array. Address them with $x[-1] to $x[-max].</p>
<p>There's also a key called 'prevmatch' in the hash. It contains the value returned by the previous call of the 'Test' method. This allows for somewhat more intelligent alerting due to state awareness.</p>

<pre>  my $prevmatch = $data-&gt;{prevmatch};
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
