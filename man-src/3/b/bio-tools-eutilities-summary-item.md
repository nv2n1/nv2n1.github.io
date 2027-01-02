---
title: "Bio::Tools::EUtilities::Summary::Item(3)"
name: "bio-tools-eutilities-summary-item"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-summary-item/"
description: "Bio::Tools::EUtilities::Summary::Item – Simple layered object for DocSum item data."
---

<p>Bio::Tools::EUtilities::Summary::Item – Simple layered object for DocSum item data.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  # Items can be nested up to three levels at this time. These levels can be
  # accessed via Item, ListItem, or StructureItem methods:
  while (my $item = $docsum-&gt;next_Item) {
     print "Name: ",$item-&gt;get_name,"\n";
     print "Data: ",$item-&gt;get_content,"\n";
     print "Type: ",$item-&gt;get_type,"\n";
     while (my $ls = $item-&gt;next_ListItem) {
        # do same here
        while (my $struct = $ls-&gt;next_StructureItem) {
           # do more stuff here
        }
     }
  }</code></pre><h2>DESCRIPTION</h2>
<p>DocSum data, as returned from esummary, normally is a simple list of item-content-content_type groups. However, items can also contain nested data to represent more complex data (such as structural data). Up to three nested layers may appear in any document summary.</p>
<p>This class contains methods to access data that can appear in a docsum for any individual item as well as describes methods to traverse the hierarchy of items present in a document summary.</p>
<p>The unique name for items are accessed via <b>get_name()</b>, the content by <b>get_content()</b> (if present), and the data type by <b>get_type()</b>. Items can have ListItems (Item objects with a <b>datatype()</b> 'list'), which in turn can have StructureItems (Item objects with a datatype of 'structure'). Items are initially traversed via a DocSum object using <b>next_Item()</b> or obtained all at once with <b>get_Items()</b>. Similarly, nested Items can be accessed by using next_ListItem/get_ListItems and next_StructureItem/get_StructureItem. A flattened list of items can be accessed with <b>get_all_Items()</b>.</p> <h3>new</h3>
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
 Note     : the behavior of this method is to remain consistent with other
            implementations of get_ids(). To retrieve the single DocSum ID use
            get_id()
</pre> <h3>get_id</h3>
<pre> Title    : get_id
 Usage    : my ($id) = $item-&gt;get_id;
 Function : returns UID of record
 Returns  : integer
 Args     : none
</pre> <h3>next_ListItem</h3>
<pre> Title    : next_ListItem
 Usage    : while (my $ls = $item-&gt;next_ListItem) {...}
 Function : iterates through ListItems (nested layer of Item)
 Returns  : single ListItem
 Args     : none
</pre> <h3>get_ListItems</h3>
<pre> Title    : get_ListItems
 Usage    : my @ls = $item-&gt;get_ListItems
 Function : returns list of, well, List Items
 Returns  : array of List Items
 Args     : none
</pre> <h3>next_StructureItem</h3>
<pre> Title    : next_StructureItem
 Usage    : while (my $struc = $ls-&gt;next_StructureItem) {...}
 Function : iterates through StructureItems (nested layer of ListItem)
 Returns  : single StructureItems
 Args     : none
</pre> <h3>get_StructureItems</h3>
<pre> Title    : get_StructureItems
 Usage    : my @structs = $ls-&gt;get_StructureItems
 Function : returns list of Structure Items
 Returns  : array of StructureItems
 Args     : none
</pre> <h3>next_subItem</h3>
<pre> Title    : next_subItem
 Usage    : while (my $it = $ls-&gt;next_subItem) {...}
 Function : iterates through the next layer of Items
 Returns  : single Item
 Args     : none
 Notes    : unlike next_ListItem and next_StructureItem, this generically
            accesses any sub Items (useful for recursive calls, for example)
</pre> <h3>get_subItems</h3>
<pre> Title    : get_subItems
 Usage    : my @items = $ls-&gt;get_subItems
 Function : returns list of sub Items
 Returns  : array of Items
 Args     : none
 Notes    : unlike get_ListItems and get_StructureItems, this generically
            accesses any sub Items (useful for recursive calls, for example)
</pre> <h3>get_name</h3>
<pre> Title    : get_name
 Usage    : my $nm = $ls-&gt;get_name
 Function : retrieves Item/ListItem/StructureItem name for this Item
 Returns  : string
 Args     : none
</pre> <h3>get_type</h3>
<pre> Title    : get_type
 Usage    : my $type = $ls-&gt;get_type
 Function : retrieves Item/ListItem/StructureItem type
 Returns  : string
 Args     : none
 Note     : this is not the same as the datatype(), which describes the
            group this Item object belongs to
</pre> <h3>get_content</h3>
<pre> Title    : get_content
 Usage    : my $data = $ls-&gt;get_content
 Function : retrieves Item/ListItem/StructureItem content (if any)
 Returns  : string
 Args     : none
</pre> <h3>rewind</h3>
<pre> Title    : rewind
 Usage    : $item-&gt;rewind()
 Function : rewinds iterators
 Returns  : none
 Args     : [optional] No arg - only rewinds current layer
           'all' - rewind all DocSum object layers
                (Items, ListItems, StructureItems)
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
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting.  This implementation
            passes an argument for layering Items/subItems
 Note     : Used generically for debugging and print_DocSums methods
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
