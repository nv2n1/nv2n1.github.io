---
title: "Bio::Tools::EUtilities::Summary::DocSum(3)"
name: "bio-tools-eutilities-summary-docsum"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-summary-docsum/"
description: "Bio::Tools::EUtilities::Summary::DocSum – Data object for document summary data from esummary."
---

<p>Bio::Tools::EUtilities::Summary::DocSum – Data object for document summary data from esummary.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  # Implement ItemContainerI
  # $foo is any ItemContainerI (current implementations are DocSum and Item itself)
  while (my $item = $foo-&gt;next_Item) { # iterate through contained Items
     # do stuff here
  }
  @items = $foo-&gt;get_Items;  # all Items in the container (hierarchy intact)
  @items = $foo-&gt;get_all_Items;  # all Items in the container (flattened)
  @items = $foo-&gt;get_Items_by_name('bar'); # Specifically named Items
  ($content) = $foo-&gt;get_contents_by_name('bar'); # content from specific Items
  ($type) = $foo-&gt;get_type_by_name('bar'); # data type from specific Items</code></pre><h2>DESCRIPTION</h2>
<p>This is the basic class for Document Summary data from NCBI eUtils, returned from esummary. This implements the simple ItemContainerI interface.</p> <h3>new</h3>
<pre> Title    : new
 Usage    :
 Function :
 Returns  :
 Args     :
</pre> <h3>get_ids</h3>
<pre> Title    : get_ids
 Usage    : my ($id) = $item-&gt;get_ids;
 Function : returns array or array ref with id
 Returns  : array or array ref
 Args     : none
 Note     : the behavior of this method remains consistent with other
            implementations of get_ids(). To retrieve the single DocSum ID
            use get_id()
</pre> <h3>get_id</h3>
<pre> Title    : get_id
 Usage    : my ($id) = $item-&gt;get_id;
 Function : returns UID of record
 Returns  : integer
 Args     : none
</pre> <h2>ItemContainerI methods</h2> <h3>next_Item</h3>
<pre> Title    : next_Item
 Usage    : while (my $item = $docsum-&gt;next_Item) {...}
 Function : iterates through Items (nested layer of Item)
 Returns  : single Item
 Args     : [optional] single arg (string)
            'flatten' - iterates through a flattened list ala
                          get_all_DocSum_Items()
</pre> <h3>get_Items</h3>
<pre> Title    : get_Items
 Usage    : my @items = $docsum-&gt;get_Items
 Function : returns list of, well, Items
 Returns  : array of Items
 Args     : none
</pre> <h3>get_all_Items</h3>
<pre> Title    : get_all_Items
 Usage    : my @items = $docsum-&gt;get_all_Items
 Function : returns flattened list of all Item objects (Items, ListItems,
            StructureItems)
 Returns  : array of Items
 Args     : none
 Note     : items are added top-down (similar order to using nested calls)
            in original list order.
             1         2        7        8
           Item  -   Item  -  Item  -  Item ...
                     |
                    | 3        6
                 ListItem - ListItem
                   |
                  | 4          5
               Structure - Structure
</pre> <h3>get_all_names</h3>
<pre> Title    : get_all_names
 Usage    : my @names = get_all_names()
 Function : Returns an array of names for all Item(s) in DocSum.
 Returns  : array of unique strings
 Args     : none
</pre> <h3>get_Items_by_name</h3>
<pre> Title    : get_Items_by_name
 Usage    : my @items = get_Items_by_name('CreateDate')
 Function : Returns named Item(s) in DocSum (indicated by passed argument)
 Returns  : array of Item objects
 Args     : string (Item name)
</pre> <h3>get_contents_by_name</h3>
<pre> Title    : get_contents_by_name
 Usage    : my ($data) = get_contents_by_name('CreateDate')
 Function : Returns content for named Item(s) in DocSum (indicated by
            passed argument)
 Returns  : array of values (type varies per Item)
 Args     : string (Item name)
</pre> <h3>get_type_by_name</h3>
<pre> Title    : get_type_by_name
 Usage    : my $data = get_type_by_name('CreateDate')
 Function : Returns data type for named Item in DocSum (indicated by
            passed argument)
 Returns  : scalar value (string) if present
 Args     : string (Item name)
</pre> <h3>rewind</h3>
<pre> Title    : rewind
 Usage    : $docsum-&gt;rewind();
 Function : rewinds DocSum iterator
 Returns  : none
 Args     : [optional]
           'recursive' - rewind all DocSum object layers
                         (Items, ListItems, StructureItems)
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting
 Note     : Used generally for debugging and for various print methods
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields &lt;cjfields@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2006-2013 by Chris Fields.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
