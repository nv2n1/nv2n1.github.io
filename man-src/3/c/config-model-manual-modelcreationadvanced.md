---
title: "Config::Model::Manual::ModelCreationAdvanced(3)"
name: "config-model-manual-modelcreationadvanced"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-manual-modelcreationadvanced/"
description: "Config::Model::Manual::ModelCreationAdvanced – Creating a model with advanced features"
---

<p>Config::Model::Manual::ModelCreationAdvanced – Creating a model with advanced features</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>Introduction</h2>
<p>The page Config::Model::Manual::ModelCreationIntroduction explains what is a configuration tree and a configuration model and how to create a simple configuration model.</p>
<p>But a configuration model can be more complex and define interactions between elements with the following features:</p>
<ul> <li>Model warp. For instance, Xorg driver options change depending on driver name (&quot;nvidia&quot;, &quot;radeon&quot;...)</li> <li>Simple computation from other elements (used for upgrades)</li> <li>References. For instance, in &quot;Xorg::Device::Radeon&quot;, &quot;Monitor-DVI-0&quot; name must refer to one of the monitors declared in &quot;Monitor&quot; section.</li>
</ul>
<p>Caveat: Xorg examples are based on Xorg 1.4 and may not be valid for Xorg 1.5 or 1.6</p> <h2>Model plugin</h2>
<p>Config::Model can also use model plugins. Each model can be augmented by model snippets stored into directory &quot;&lt;model_name&gt;.d&quot;. All files found there are merged to existing model.</p>
<p>For instance, this model in file &quot;.../Config/Model/models/Fstab/Fsline.pl&quot;:</p>

<pre> {
    name =&gt; &quot;Fstab::Fsline&quot;,
    element =&gt; [
        fs_vfstype =&gt; {
            type =&gt; 'leaf',
            value_type =&gt; 'enum',
            choice =&gt; [ qw/ext2 ext3/ ],
        },
        fs_mntopts =&gt; {
            type =&gt; 'warped_node',
            follow =&gt; { 'f1' =&gt; '- fs_vfstype' },
            rules =&gt; [
                {
                    when =&gt; '$f1 eq \'ext2\'',
                    apply =&gt; { 'config_class_name' =&gt; 'Fstab::Ext2FsOpt' },
                },
                {
                    when =&gt; '$f1 eq \'ext3\'',
                    apply =&gt; { 'config_class_name' =&gt; 'Fstab::Ext3FsOpt' },
                }
            ],
        }
    ]
 }
</pre>
<p>can be augmented with the content of &quot;.../Config/Model/models/Fstab/Fsline.d/addext4.pl&quot;:</p>

<pre> {
    name =&gt; &quot;Fstab::Fsline&quot;,
    element =&gt; [
        fs_vfstype =&gt; { choice =&gt; [ qw/ext4/ ], },
        fs_mntopts =&gt; {
            rules =&gt; [
                {
                    when =&gt; q!$f1 eq 'ext4'!,
                    apply =&gt;{ 'config_class_name' =&gt; 'Fstab::Ext4FsOpt' },
                }
            ],
        },
    ]
 } ;
</pre>
<p>Then, the merged model will feature &quot;fs_vfstype&quot; with choice &quot;ext2 ext4 ext4&quot;. Likewise, &quot;fs_mntopts&quot; will feature rules for the 3 filesystems.</p>
<p>Under the hood, &quot;augment_config_class&quot; in Config::Model method is used to load model snippets.</p> <h2>Model warp</h2>
<p>From a user's point of view, model warp looks like the structure or properties of the configuration is changing (or adapting) dynamically depending on the values being entered. For instance, when changing a driver name from &quot;fglrx&quot; to &quot;radeon&quot;, some options disappear from the GUI and some other options pop-in.</p>
<p>Model warping need not be that spectacular and can have more subtle effect like changing a default value.</p>
<p>Of course, there's no magic, model warp properties needs to be prepared and declared in the model.</p> <h3>Warped value</h3>
<p>Let's start simple with value warp: the properties of a single value is changed dynamically. Let's imagine a configuration file with 2 values: <i>size</i> which can be set to <i>big</i> or <i>small</i> and <i>length</i> whose maximum value is 10 when size is small and 50 when size is big. (this may be dumb, but it's for the sake of the example).</p>
<p>So the basic model without warp is</p>

<pre> element =&gt; [
              size =&gt; { type =&gt; 'leaf',
                        value_type =&gt; 'enum',
                        choice     =&gt; ['big','small'],
                      },
              length =&gt; { type =&gt; 'leaf',
                          value_type =&gt; 'integer',
                          max =&gt; '10',
                        },
            ]
</pre>
<p>Now we need to declare the relationship between <i>size</i> and <i>length</i> to be able to change dynamically the <i>max</i> property.</p>
<p>This setup is made of 2 specifications:</p>
<ul> <li>what is the element that triggers the change (called <i>warp master</i> in the doc)</li> <li>what is the effect of the warp master change</li>
</ul>
<p>The first is done with a declaration of the <i>path</i> to <i>follow</i> to find the warp master (associated to a variable). The second is a set of value properties:</p>

<pre> element =&gt; [
   size =&gt; {
     type =&gt; 'leaf',
     value_type =&gt; 'enum',
     choice     =&gt; ['big','small'],
   },
   length =&gt; {
     type =&gt; 'leaf',
     value_type =&gt; 'integer',
     warp =&gt; {                         # change specification
       follow =&gt; {                     # declare what trigger the change
         size_type =&gt; '- size'         # size_type: go 1 level above and fetch
                                       #            size value
       },
       rules  =&gt; [
         {   # how to apply change
             when =&gt; '$size_type eq &quot;small&quot;',
             apply =&gt; {
                 # set max to 10 when size is small
                 max =&gt; 10
             }
         },
         {
             when =&gt; '$size_type eq &quot;big&quot;',
             apply =&gt; {
                 # set max to 50 when size is big
                 max =&gt; 50
             },
         },
       ],
     }
  ]
</pre> <h3>Warp in or warp out an element</h3>
<p>Here's a real use case scenario from OpenSsh.</p>
<p>&quot;ssh_config&quot; enables a user to set up a tunnel through ssh. The input of this tunnel can listen to localhost (default) or to other hosts. These other hosts are specified by the <i>bind_adress</i> part of the &quot;LocalForward&quot; parameter.</p>
<p>But this bind address is ignored if &quot;GatewayPorts&quot; is false (which is the default).</p>
<p>In order to present only meaningful parameters to the user, <i>bind_address</i> parameter must be hidden when &quot;GatewayPorts&quot; is false and shown when &quot;GatewayPorts&quot; is true.</p>
<p>Here's the recipe. First create a boolean element for &quot;GatewayPorts&quot;:</p>

<pre> GatewayPorts =&gt; {
    type =&gt; 'leaf',
    value_type =&gt; 'boolean',
    upstream_default =&gt; 0,
 },
</pre>
<p>And &quot;LocalForward&quot; that provides <i>bind_address</i> parameter:</p>

<pre> LocalForward =&gt; {
   type =&gt; 'list',
   cargo =&gt; {
     type =&gt; 'node',
     config_class_name =&gt; 'Ssh::PortForward'
   },
   summary =&gt; 'Local port forwarding',
 }
</pre>
<p>In &quot;Ssh::PortForward&quot; configuration class, declare <i>bind_address</i> with the warp instructions:</p>

<pre> bind_address =&gt; {
   type =&gt; 'leaf',
   value_type =&gt; 'uniline',
   level =&gt; 'hidden',             # by default, is hidden from user
   warp =&gt; {                      # instructions to show bind_address
     follow =&gt; {                  # specify what does trigger the change
        gp =&gt; '- - GatewayPorts'  # gp: go to 2 levels above in tree ('- -') and
                                  #     fetch GatewayPorts value
     },
     rules =&gt; [                   # specify how to apply the change triggered by gp
       {
          when =&gt; '$gp',          # apply change when $gp is true
          apply =&gt; {
              level =&gt; 'normal'   # set level to normal (instead of 'hidden'). This change
                                  #     will show this parameter in the UI
          }
       }
     ]
   },
 },
</pre> <h3>warped node</h3>
<p>Sometimes, warping a value line by line is not practical. For instance, in &quot;/etc/fstab&quot; the mount options of a file system change drastically from one file system to another. In this case, it's better to swap a configuration class with another.</p>
<p>For instance, swap &quot;vfat&quot; mount options with &quot;ext3&quot; mount options when a file system is changed from &quot;vfat&quot; to &quot;ext3&quot;.</p>
<p>Here's how this can be done. First declare the &quot;fstype&quot; parameter:</p>

<pre> fs_vfstype =&gt; {
   type =&gt; 'leaf',
   mandatory =&gt; 1,
   value_type =&gt; 'enum',
   choice =&gt; [ 'auto', 'davfs', 'vfat', 'ext2', 'ext3', ] , # etc ...
 }
</pre>
<p>Then declare &quot;mntopts&quot; as a <b>warped_node</b> (not a simple &quot;node&quot;)) that uses &quot;fs_vfstype&quot; to swap one config class with another:</p>

<pre> fs_mntopts =&gt; {
   type =&gt; 'warped_node', # a shape-shifting node
   follow =&gt; {
     f1 =&gt; '- fs_vfstype' , # use fs_vfstype as a trigger
   },
   rules =&gt; [
     # condition     =&gt; effect: config class to swap in
     { when =&gt; &quot;$f1 eq 'proc'&quot;, apply =&gt; { config_class_name =&gt; 'Fstab::CommonOptions' }},
     { when =&gt; &quot;$f1 eq 'auto'&quot;, apply =&gt; { config_class_name =&gt; 'Fstab::CommonOptions' }},
     { when =&gt; &quot;$f1 eq 'vfat'&quot;, apply =&gt; { config_class_name =&gt; 'Fstab::CommonOptions' }},
     { when =&gt; &quot;$f1 eq 'swap'&quot;, apply =&gt; { config_class_name =&gt; 'Fstab::SwapOptions'   }},
     { when =&gt; &quot;$f1 eq 'ext3'&quot;, apply =&gt; { config_class_name =&gt; 'Fstab::Ext3FsOpt'     }},
     # etc ...
   ]
  }
</pre>  <h2>Computation and migrations</h2> <h3>Cascaded warp</h3>
<p>Config::Model also supports cascaded warps: A warped value is dependent on another value which is itself a warped value.</p> <h2>Feedback welcome</h2>
<p>Feel free to send comments and suggestion about this page at</p>

<pre> config-model-users at lists dot sourceforge dot net.
</pre> <h2>AUTHORS</h2>
<p>Dominique Dumont &lt;ddumont at cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
