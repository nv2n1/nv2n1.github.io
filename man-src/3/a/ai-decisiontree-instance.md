---
title: "AI::DecisionTree::Instance(3)"
name: "ai-decisiontree-instance"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ai-decisiontree-instance/"
description: "AI::DecisionTree::Instance – C-struct wrapper for training instances"
---

<p>AI::DecisionTree::Instance – C-struct wrapper for training instances</p> <h2>SYNOPSIS</h2>
<pre><code>  use AI::DecisionTree::Instance;
  
  my $i = new AI::DecisionTree::Instance([3,5], 7, 'this_instance');
  $i-&gt;value_int(0) == 3;
  $i-&gt;value_int(1) == 5;
  $i-&gt;result_int == 7;</code></pre><h2>DESCRIPTION</h2>
<p>This class is just a simple Perl wrapper around a C struct embodying a single training instance. Its purpose is to reduce memory usage. In a &quot;typical&quot; training set with about 1000 instances, memory usage can be reduced by about a factor of 5 (from 43.7M to 8.2M in my test program).</p>
<p>A fairly tight loop is also implemented that helps speed up the train() AI::DecisionTree method by about a constant factor of 4.</p>
<p>Please do not consider this interface stable - I change it whenever I have a new need in AI::DecisionTree.</p> <h2>AUTHOR</h2>
<p>Ken Williams, ken@mathforum.org</p> <h2>SEE ALSO</h2>
<p>AI::DecisionTree</p>
