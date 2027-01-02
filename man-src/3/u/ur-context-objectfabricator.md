---
title: "UR::Context::ObjectFabricator(3)"
name: "ur-context-objectfabricator"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-context-objectfabricator/"
description: "UR::Context::ObjectFabricator – Track closures used to fabricate objects from data sources"
---

<p>UR::Context::ObjectFabricator – Track closures used to fabricate objects from data sources</p> <h2>DESCRIPTION</h2>
<p>Object Fabricators are closures that accept listrefs of data returned by data source iterators, take slices out of them, and construct UR objects out of the results. They also handle updating the query cache and merging changed DB data with previously cached objects.</p>
<p>UR::Context::ObjectFabricator objects are used internally by UR::Context, and not intended to be used directly.</p> <h2>METHODS</h2>
<dl> 
<dt>create_for_loading_template</dt> 
<dd> <pre>  my $fab = UR::Context::ObjectFabricator-&gt;create_for_loading_template(
                $context, $loading_tmpl_hashref, $template_data,
                $rule, $rule_template, $values, $dsx);
    </pre> <p>Returns an object fabricator instance that is able to construct objects of the rule's target class from rows of data returned by data source iterators. Object fabricators are used a part of the object loading process, and are called by <b>UR::Context::get_objects_for_class_and_rule()</b> to transform a row of data returned by a data source iterator into a UR object.</p> <p>For each class involved in a get request, the system prepares a loading template that describes which columns of the data source data are to be used to construct an instance of that class. For example, in the case where a <b>get()</b> is done on a child class, and the parent and child classes store data in separate tables linked by a relation-property/foreign-key, then the query against the data source will involve and SQL join (for RDBMS data sources). That join will produce a result set that includes data from both tables.</p> <p>The $loading_tmpl_hashref will have information about which columns of that result set map to which properties of each involved class. The heart of the fabricator closure is a list slice extracting the data for that class and assigning it to a hash slice of properties to fill in the initial object data for its class. The remainder of the closure is bookkeeping to keep the object cache ($UR::Context::all_objects_loaded) and query cache ($UR::Context::all_params_loaded) consistent.</p> <p>The interaction of the object fabricator, the query cache, object cache pruner and object loading iterators that may or may not have loaded all their data requires that the object fabricators keep a list of changes they plan to make to the query cache instead of applying them directly. When the Underlying Context Loading iterator has loaded the last row from the Data Source Iterator, it calls finalize() on the object fabricator to tell it to go ahead and apply its changes; essentially treating that data as a transaction.</p> </dd> 
<dt>all_object_fabricators</dt> 
<dd> <pre>  my @fabs = UR::Context::ObjectFabricator-&gt;all_object_fabricators();
    </pre> <p>Returns a list of all object fabricators that have not yet been finalized</p> </dd> 
<dt>fabricate</dt> 
<dd> <pre>  my $ur_object = $fab-&gt;fabricate([columns,from,data,source]);
    </pre> <p>Given a listref of data pulled from a data source iterator, it slices out the appropriate columns from the list and constructs a single object to return.</p> </dd> 
<dt>is_loading_in_progress_for_boolexpr</dt> 
<dd> <pre>    my $bool = $fab-&gt;is_loading_in_progress_for_boolexpr($boolexpr);
    </pre> <p>Given a UR::BoolExpr instance, it returns true if the given fabricator is prepared to construct objects matching this boolexpr. This is used by UR::Context to know if other iterators are still pulling in objects that could match another iterator's boolexpr, and it should therefore not trust that the object cache is conplete.</p> </dd> 
<dt>finalize</dt> 
<dd> <pre>  $fab-&gt;finalize();
    </pre> <p>Indicates to the iterator that the caller is done using it for constructing objects, probably because the data source has no more data or the iterator that was using this fabricator has gone out of scope.</p> </dd> 
<dt>apply_all_params_loaded</dt> 
<dd> <pre>  $fab-&gt;apply_all_params_loaded();
    </pre> <p>As the fabricator constructs objects, it buffers changes to all_params_loaded (the Context's query cache) to maintain consistency if multiple iterators are working concurrently. At the appripriate time, call <b>apply_all_params_loaded()</b> to take those changes and apply them to the current Context's all_params_loaded.</p> </dd>
</dl>
