---
title: "AI::DecisionTree(3)"
name: "ai-decisiontree"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ai-decisiontree/"
description: "AI::DecisionTree – Automatically Learns Decision Trees"
---

<p>AI::DecisionTree – Automatically Learns Decision Trees</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>  use AI::DecisionTree;
  my $dtree = new AI::DecisionTree;
  
  # A set of training data for deciding whether to play tennis
  $dtree-&gt;add_instance
    (attributes =&gt; {outlook     =&gt; 'sunny',
                    temperature =&gt; 'hot',
                    humidity    =&gt; 'high'},
     result =&gt; 'no');
  
  $dtree-&gt;add_instance
    (attributes =&gt; {outlook     =&gt; 'overcast',
                    temperature =&gt; 'hot',
                    humidity    =&gt; 'normal'},
     result =&gt; 'yes');
  ... repeat for several more instances, then:
  $dtree-&gt;train;
  
  # Find results for unseen instances
  my $result = $dtree-&gt;get_result
    (attributes =&gt; {outlook     =&gt; 'sunny',
                    temperature =&gt; 'hot',
                    humidity    =&gt; 'normal'});</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;AI::DecisionTree&quot; module automatically creates so-called &quot;decision trees&quot; to explain a set of training data. A decision tree is a kind of categorizer that use a flowchart-like process for categorizing new instances. For instance, a learned decision tree might look like the following, which classifies for the concept &quot;play tennis&quot;:</p>

<pre>                   OUTLOOK
                   /  |  \
                  /   |   \
                 /    |    \
           sunny/  overcast \rainy
               /      |      \
          HUMIDITY    |       WIND
          /  \       *no*     /  \
         /    \              /    \
    high/      \normal      /      \
       /        \    strong/        \weak
     *no*      *yes*      /          \
                        *no*        *yes*
</pre>
<p>(This example, and the inspiration for the &quot;AI::DecisionTree&quot; module, come directly from Tom Mitchell's excellent book &quot;Machine Learning&quot;, available from McGraw Hill.)</p>
<p>A decision tree like this one can be learned from training data, and then applied to previously unseen data to obtain results that are consistent with the training data.</p>
<p>The usual goal of a decision tree is to somehow encapsulate the training data in the smallest possible tree. This is motivated by an &quot;Occam's Razor&quot; philosophy, in which the simplest possible explanation for a set of phenomena should be preferred over other explanations. Also, small trees will make decisions faster than large trees, and they are much easier for a human to look at and understand. One of the biggest reasons for using a decision tree instead of many other machine learning techniques is that a decision tree is a much more scrutable decision maker than, say, a neural network.</p>
<p>The current implementation of this module uses an extremely simple method for creating the decision tree based on the training instances. It uses an Information Gain metric (based on expected reduction in entropy) to select the &quot;most informative&quot; attribute at each node in the tree. This is essentially the ID3 algorithm, developed by J. R. Quinlan in 1986. The idea is that the attribute with the highest Information Gain will (probably) be the best attribute to split the tree on at each point if we're interested in making small trees.</p> <h2>METHODS</h2> <h3>Building and Querying the Tree</h3>
<dl> 
<dt>new(...parameters...)</dt> 
<dd>Creates a new decision tree object and returns it. Accepts the following parameters:</dd>
</dl> <dl> 
<dt>noise_mode</dt> 
<dd>Controls the behavior of the train() method when &quot;noisy&quot; data is encountered. Here &quot;noisy&quot; means that two or more training instances contradict each other, such that they have identical attributes but different results. <p>If &quot;noise_mode&quot; is set to &quot;fatal&quot; (the default), the train() method will throw an exception (die). If &quot;noise_mode&quot; is set to &quot;pick_best&quot;, the most frequent result at each noisy node will be selected.</p> </dd> 
<dt>prune</dt> 
<dd>A boolean &quot;prune&quot; parameter which specifies whether the tree should be pruned after training. This is usually a good idea, so the default is to prune. Currently we prune using a simple minimum-description-length criterion.</dd> 
<dt>verbose</dt> 
<dd>If set to a true value, some status information will be output while training a decision tree. Default is false.</dd> 
<dt>purge</dt> 
<dd>If set to a true value, the do_purge() method will be invoked during train(). The default is true.</dd> 
<dt>max_depth</dt> 
<dd>Controls the maximum depth of the tree that will be created during train(). The default is 0, which means that trees of unlimited depth can be constructed.</dd>
</dl> 
<dl> 
<dt>add_instance(attributes =&gt; \%hash, result =&gt; $string, name =&gt; $string)</dt> 
<dd>Adds a training instance to the set of instances which will be used to form the tree. An &quot;attributes&quot; parameter specifies a hash of attribute-value pairs for the instance, and a &quot;result&quot; parameter specifies the result. <p>An optional &quot;name&quot; parameter lets you give a unique name to each training instance. This can be used in coordination with the set_results() method below.</p> </dd> 
<dt><b>train()</b></dt> 
<dd>Builds the decision tree from the list of training instances. If a numeric &quot;max_depth&quot; parameter is supplied, the maximum tree depth can be controlled (see also the new() method).</dd> 
<dt>get_result(attributes =&gt; \%hash)</dt> 
<dd>Returns the most likely result (from the set of all results given to add_instance()) for the set of attribute values given. An &quot;attributes&quot; parameter specifies a hash of attribute-value pairs for the instance. If the decision tree doesn't have enough information to find a result, it will return &quot;undef&quot;.</dd> 
<dt><b>do_purge()</b></dt> 
<dd>Purges training instances and their associated information from the DecisionTree object. This can save memory after training, and since the training instances are implemented as C structs, this turns the DecisionTree object into a pure-perl data structure that can be more easily saved with &quot;Storable.pm&quot;, for instance.</dd> 
<dt><b>purge()</b></dt> 
<dd>Returns true or false depending on the value of the tree's &quot;purge&quot; property. An optional boolean argument sets the property.</dd> 
<dt>copy_instances(from =&gt; $other_tree)</dt> 
<dd>Allows two trees to share the same set of training instances. More commonly, this lets you train one tree, then re-use its instances in another tree (possibly changing the instance &quot;result&quot; values using set_results()), which is much faster than re-populating the second tree's instances from scratch.</dd> 
<dt>set_results(\%results)</dt> 
<dd>Given a hash that relates instance names to instance result values, change the result values as specified.</dd>
</dl> <h3>Tree Introspection</h3>
<dl> 
<dt><b>instances()</b></dt> 
<dd>Returns a reference to an array of the training instances used to build this tree.</dd> 
<dt><b>nodes()</b></dt> 
<dd>Returns the number of nodes in the trained decision tree.</dd> 
<dt><b>depth()</b></dt> 
<dd>Returns the depth of the tree. This is the maximum number of decisions that would need to be made to classify an unseen instance, i.e. the length of the longest path from the tree's root to a leaf. A tree with a single node would have a depth of zero.</dd> 
<dt><b>rule_tree()</b></dt> 
<dd>Returns a data structure representing the decision tree. For instance, for the tree diagram above, the following data structure is returned:  <pre> [ 'outlook', {
     'rain' =&gt; [ 'wind', {
         'strong' =&gt; 'no',
         'weak' =&gt; 'yes',
     } ],
     'sunny' =&gt; [ 'humidity', {
         'normal' =&gt; 'yes',
         'high' =&gt; 'no',
     } ],
     'overcast' =&gt; 'yes',
 } ]
    </pre> <p>This is slightly remniscent of how XML::Parser returns the parsed XML tree.</p> <p>Note that while the ordering in the hashes is unpredictable, the nesting is in the order in which the criteria will be checked at decision-making time.</p> </dd> 
<dt><b>rule_statements()</b></dt> 
<dd>Returns a list of strings that describe the tree in rule-form. For instance, for the tree diagram above, the following list would be returned (though not necessarily in this order - the order is unpredictable):  <pre>  if outlook='rain' and wind='strong' -&gt; 'no'
  if outlook='rain' and wind='weak' -&gt; 'yes'
  if outlook='sunny' and humidity='normal' -&gt; 'yes'
  if outlook='sunny' and humidity='high' -&gt; 'no'
  if outlook='overcast' -&gt; 'yes'
    </pre> <p>This can be helpful for scrutinizing the structure of a tree.</p> <p>Note that while the order of the rules is unpredictable, the order of criteria within each rule reflects the order in which the criteria will be checked at decision-making time.</p> </dd> 
<dt><b>as_graphviz()</b></dt> 
<dd>Returns a &quot;GraphViz&quot; object representing the tree. Requires that the GraphViz module is already installed, of course. The object returned will allow you to create PNGs, GIFs, image maps, or whatever graphical representation of your tree you might want. <p>A &quot;leaf_colors&quot; argument can specify a fill color for each leaf node in the tree. The keys of the hash should be the same as the strings appearing as the &quot;result&quot; parameters given to add_instance(), and the values should be any GraphViz-style color specification.</p> <p>Any additional arguments given to as_graphviz() will be passed on to GraphViz's new() method. See the GraphViz docs for more info.</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>A few limitations exist in the current version. All of them could be removed in future versions - especially with your help. =)</p>
<dl> 
<dt>No continuous attributes</dt> 
<dd>In the current implementation, only discrete-valued attributes are supported. This means that an attribute like &quot;temperature&quot; can have values like &quot;cool&quot;, &quot;medium&quot;, and &quot;hot&quot;, but using actual temperatures like 87 or 62.3 is not going to work. This is because the values would split the data too finely - the tree-building process would probably think that it could make all its decisions based on the exact temperature value alone, ignoring all other attributes, because each temperature would have only been seen once in the training data. <p>The usual way to deal with this problem is for the tree-building process to figure out how to place the continuous attribute values into a set of bins (like &quot;cool&quot;, &quot;medium&quot;, and &quot;hot&quot;) and then build the tree based on these bin values. Future versions of &quot;AI::DecisionTree&quot; may provide support for this. For now, you have to do it yourself.</p> </dd>
</dl> <h2>TO DO</h2>
<p>All the stuff in the LIMITATIONS section. Also, revisit the pruning algorithm to see how it can be improved.</p> <h2>AUTHOR</h2>
<p>Ken Williams, ken@mathforum.org</p> <h2>SEE ALSO</h2>
<p>Mitchell, Tom (1997). Machine Learning. McGraw-Hill. pp 52-80.</p>
<p>Quinlan, J. R. (1986). Induction of decision trees. Machine Learning, 1(1), pp 81-106.</p>
<p>perl, GraphViz</p>
