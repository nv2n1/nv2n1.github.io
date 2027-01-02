---
title: "Algorithm::SVM::DataSet(3)"
name: "algorithm-svm-dataset"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-svm-dataset/"
description: "Algorithm::SVM::DataSet – A DataSet object for the Algorithm::SVM Support Vector Machine."
---

<p>Algorithm::SVM::DataSet – A DataSet object for the Algorithm::SVM Support Vector Machine.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::SVM::DataSet;
  # Create a new dataset.
  $ds = new Algorithm::SVM::DataSet(Label =&gt; 1,
                                    Data  =&gt; [ 0.12, 0.25, 0.33, 0.98 ]);
  # Retrieve/set the label.
  $label = $ds-&gt;label();
  $ds-&gt;label(1976);
  # Retrieve/set the attribute with an index of 0.
  $attr = $ds-&gt;attribute(0);
  $ds-&gt;attribute(0, 0.2621);</code></pre><h2>DESCRIPTION</h2>
<p>Algorithm::SVM::DataSet is a representation of the datasets passed to Algorithm::SVM object for training or classification. Each dataset has an associated label, which classifies it as being part of a specific group. A dataset object also has one or more key/value pairs corresponding to the attributes that will be used for classification. Values equal to zero will not be stored, and are returned by default if no key/value pair exists. This sparse format saves memory, and is treated in exactly the same way by libsvm.</p> <h2>CONSTRUCTORS</h2>
<pre> $ds = new Algorithm::SVM::DataSet(Label =&gt; 1,
                                   Data  =&gt; [ 0.12, 0.25, 0.33, 0.98 ]);
</pre>
<p>The Algorithm::SVM::DataSet constructor accepts two optional named parameters: Label and Data. Label is used to set the class to which the dataset belongs, and Data is used to set any initial values. Data should be an arrayref of numerical values. Each value in the arrayref is assumed to have a key corresponding to its index in the array.</p>

<pre>  ie) In the above example, 0.12 has a key of 0, 0.25 has a key of 1,
      0.33 has a key of 2, etc.
</pre> <h2>METHODS</h2>
<pre>  $label = $ds-&gt;label();
  $ds-&gt;label(1976);
</pre>
<p>The label method is used to set or retrieve the DataSets label value. Parameters and return values should be numeric values.</p>

<pre>  $attr = $ds-&gt;attribute(0);
  $ds-&gt;attribute(0, 0.2621);
</pre>
<p>The attribute method is used to set dataset attribute values. If a single value is provided, the method will return the corresponding value. If two value are provided, the method will set the first parameter to the value of the second.</p>

<pre>  $ds-&gt;asArray();
</pre>
<p>The asArray method returns the contents of a DataSet object in an efficient way. An optional parameter, $numAttr, can be used to pad the array with zeros if the number of attributes is not known from the beginning (e.g. when creating a word vector on the fly, since all keys not given are automatically assumed to be zero)</p> <h2>MAINTAINER</h2>
<p>Matthew Laird &lt;matt@brinkman.mbb.sfu.ca&gt; Alexander K. Seewald &lt;alex@seewald.at&gt;</p> <h2>SEE ALSO</h2>
<p>Algorithm::SVM</p>
