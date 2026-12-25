---

title: "ibv_destroy_flow_action(3)"
name: "ibv_destroy_flow_action"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_destroy_flow_action/"
description: "ibv_flow_action_esp – Flow action esp for verbs"
---

<p>ibv_flow_action_esp – Flow action esp for verbs</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_flow_action *
ibv_create_flow_action_esp(<b>struct</b> ibv_context *ctx,
               <b>struct</b> ibv_flow_action_esp *esp);
int
ibv_modify_flow_action_esp(<b>struct</b> ibv_flow_action *action,
               <b>struct</b> ibv_flow_action_esp *esp);
int ibv_destroy_flow_action(<b>struct</b> ibv_flow_action *action);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An IPSEC ESP flow steering action allows a flow steering rule to decrypt or encrypt a packet after matching. Each action contains the necessary information for this operation in the <i>params</i> argument.</p>
<p>After the crypto operation the packet will continue to be processed by flow steering rules until it reaches a final action of discard or delivery.</p>
<p>After the action is created, then it should be associated with a <i>struct ibv_flow_attr</i> using <i>struct</i> <i>ibv_flow_spec_action_handle</i> flow specification. Each action can be associated with multiple flows, and <i>ibv_modify_flow_action_esp</i> will alter all associated flows simultaneously.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ctx</i></dt> 
<dd>RDMA device context to create the action on.</dd> 
<dt><i>esp</i></dt> 
<dd>ESP parameters and key material for the action.</dd> 
<dt><i>action</i></dt> 
<dd>Existing action to modify ESP parameters.</dd>
</dl> <h3><i>action</i> Argument</h3>
<dl> 
 
<dd> <pre><b>struct</b> ibv_flow_action_esp {
    <b>struct</b> ibv_flow_action_esp_attr *esp_attr;
    <i>/* See Key Material */</i>
    uint16_t        keymat_proto;
    uint16_t        keymat_len;
    void           *keymat_ptr;
    <i>/* See Replay Protection */</i>
    uint16_t        replay_proto;
    uint16_t        replay_len;
    void           *replay_ptr;
    <b>struct</b> ibv_flow_action_esp_encap *esp_encap;
    uint32_t        comp_mask;
    uint32_t        esn;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid.</dd> 
<dt><i>esn</i></dt> 
<dd>The starting value of the ESP extended sequence number. Valid only if <i>IBV_FLOW_ACTION_ESP_MASK_ESN</i> is set in <i>comp_mask</i>.</dd>
</dl>
<p>The 32 bits of <i>esn</i> will be used to compute the full 64 bit ESN required for the AAD construction. When in <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_INLINE_CRYPTO</i> mode, the implementation will automatically track rollover of the lower 32 bits of the ESN. However, an update of the window is required once every 2^31 sequences. When in <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLOAD</i> mode this value is automatically incremended and it is also used for anti-replay checks.</p>
<dl> 
<dt><i>esp_attr</i></dt> 
<dd>See <i>ESP Attributes</i>. May be NULL on modify.</dd> 
<dt><i>keymat_proto</i>, <i>keymat_len</i>, <i>keymat_ptr</i></dt> 
<dd>Describe the key material and encryption standard to use. May be NULL on modify.</dd> 
<dt><i>replay_proto</i>, <i>replay_len</i>, <i>replay_ptr</i></dt> 
<dd>Describe the replay protection scheme used to manage sequence numbers and prevent replay attacks. This field is only valid in full offload mode. May be NULL on modify.</dd> 
<dt><i>esp_encap</i></dt> 
<dd>Describe the encapsulation of ESP packets such as the IP tunnel and/or UDP encapsulation. This field is only valid in full offload mode. May be NULL on modify.</dd>
</dl> <h3>ESP attributes</h3>
<dl> 
 
<dd> <pre><b>struct</b> ibv_flow_action_esp_attr {
    uint32_t   spi;
    uint32_t   seq;
    uint32_t   tfc_pad;
    uint32_t   flags;
    uint64_t   hard_limit_pkts;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>flags</i></dt> 
<dd>A bitwise OR of the various <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS</i> described below.</dd>
</dl> <dl> 
<dt><i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_DECRYPT</i>, <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_ENCRYPT</i></dt> 
<dd>The action will decrypt or encrypt a packet using the provided keying material.</dd>
</dl>
<p>The implementation may require that encrypt is only used with an egress flow steering rule, and that decrypt is only used with an ingress flow steering rule.</p> <h3>Full Offload Mode</h3>
<p>When <i>esp_attr</i> flag <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLOAD</i> is set the ESP header and trailer are added and removed automatically during the cipher operation. In this case the <i>esn</i> and <i>spi</i> are used to populate and check the ESP header, and any information from the <i>keymat</i> (eg a IV) is placed in the headers and otherwise handled automatically.</p>
<p>For decrypt the hardware will perform anti-replay.</p>
<p>Decryption failure will cause the packet to be dropped.</p>
<p>This action must be combined with the flow steering that identifies the packets protected by the SA defined in this action.</p>
<p>The following members of the esp_attr are used only in full offload mode:</p>
<dl> 
<dt><i>spi</i></dt> 
<dd>The value for the ESP Security Parameters Index. It is only used for <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLAOD</i>.</dd> 
<dt><i>seq</i></dt> 
<dd>The initial 32 lower bytes of the sequence number. This is the value of the ESP sequence number. It is only used for <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLAOD</i>.</dd> 
<dt><i>tfc_pad</i></dt> 
<dd>The length of Traffic Flow Confidentiality Padding as specified by RFC4303. If it is set to zero no additional padding is added. It is only used for <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLAOD</i>.</dd> 
<dt><i>hard_limit_pkts</i></dt> 
<dd>The hard lifetime of the SA measured in number of packets. As specified by RFC4301. After this limit is reached the action will drop future packets to prevent breaking the crypto. It is only used for <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLAOD</i>.</dd>
</dl> <h3>Inline Crypto Mode</h3>
<p>When <i>esp_attr</i> flag <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_INLINE_CRYPTO</i> is set the user must providate packets with additional headers.</p>
<p>For encrypt the packet must contain a fully populated IPSEC packet except the data payload is left un-encrypted and there is no IPsec trailer. If the IV must be unpredictable, then a flag should indicate the transofrmation such as <i>IB_UVERBS_FLOW_ACTION_IV_ALGO_SEQ</i>.</p>
<p><i>IB_UVERBS_FLOW_ACTION_IV_ALGO_SEQ</i> means that the IV is incremented sequentually. If the IV algorithm is supported by HW, then it could provide support for LSO offload with ESP inline crypto.</p>
<p>Finally, the IV used to encrypt the packet replaces the IV field provided, the payload is encrypted and authenticated, a trailer with padding is added and the ICV is added as well.</p>
<p>For decrypt the packet is authenticated and decrypted in-place, resulting in a decrypted IPSEC packet with no trailer. The result of decryption and authentication can be retrieved from an extended CQ via the <i>ibv_wc_read_XXX(3)</i> function.</p>
<p>This mode must be combined with the flow steering including <i>IBV_FLOW_SPEC_IPV4</i> and <i>IBV_FLOW_SPEC_ESP</i> to match the outer packet headers to ensure that the action is only applied to IPSEC packets with the correct identifiers.</p>
<p>For inline crypto, we have some special requirements to maintain a stateless ESN while maintaining the same parameters as software. The system supports offloading a portion of the IPSEC flow, enabling a single flow to be split between multiple NICs.</p> <h3>Determining the ESN for Ingress Packets</h3>
<p>We require a “modify” command once every 2^31 packets. This modify command allows the implementation in HW to be stateless, as follows:</p>
<dl> 
 
<dd> <pre>           ESN 1                       ESN 2                      ESN 3
|-------------*-------------|-------------*-------------|-------------*
^             ^             ^             ^             ^             ^
    </pre> </dd>
</dl>
<p>^ - marks where command invoked to update the SA ESN state machine.</p>
<p>| - marks the start of the ESN scope (0-2^32-1). At this point move SA ESN “new_window” bit to zero and increment ESN.</p>
<p>* - marks the middle of the ESN scope (2^31). At this point move SA ESN “new_window” bit to one.</p>
<p>For decryption the implementation uses the following state machine to determine ESN:</p>
<dl> 
 
<dd> <pre><b>if</b> (!overlap) {
    use esn <i>// regardless of packet.seq</i>
} <b>else</b> { <i>// new_window</i>
    <b>if</b> (packet.seq &gt;= 2^31)
        use esn
    <b>else</b> <i>// packet.seq &lt; 2^31</i>
        use esn+1
}
    </pre> </dd>
</dl>
<p>This mechanism is controlled by the <i>esp_attr</i> flag:</p>
<dl> 
<dt><i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_ESN_NEW_WINDOW</i></dt> 
<dd>This flag is only used to provide stateless ESN support for inline crypto. It is used only for <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_INLINE_CRYPTO</i> and <i>IBV_FLOW_ACTION_ESP_MASK_ESN</i>.</dd>
</dl>
<p>Setting this flag indicates that the bottom of the replay window is between 2^31 - 2^32.</p> <h3>Key Material for AES GCM (<i>IBV_ACTION_ESP_KEYMAT_AES_GCM</i>)</h3>
<p>The AES GCM crypto algorithm as defined by RFC4106. This struct is to be provided in <i>keymat_ptr</i> when <i>keymat_proto</i> is set to <i>IBV_ACTION_ESP_KEYMAT_AES_GCM</i>.</p>
<dl> 
 
<dd> <pre><b>struct</b> ibv_flow_action_esp_aes_keymat_aes_gcm {
    uint64_t   iv;
    uint32_t   iv_algo; <i>/* Use enum ib_uverbs_flow_action_esp_aes_gcm_keymat_iv_algo */</i>
    uint32_t   salt;
    uint32_t   icv_len;
    uint32_t   key_len;
    uint32_t   aes_key[256 / 32];
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>iv</i></dt> 
<dd>The starting value for the initialization vector used only with <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLOAD</i> encryption as defined in RFC4106. This field is ignored for <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_INLINE_CRYPTO</i>.</dd>
</dl>
<p>For a given key, the IV MUST NOT be reused.</p>
<dl> 
<dt><i>iv_algo</i></dt> 
<dd>The algorithm used to transform/generate new IVs with <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLOAD</i> encryption.</dd>
</dl>
<p>The only supported value is <i>IB_UVERBS_FLOW_ACTION_IV_ALGO_SEQ</i> to generate sequantial IVs.</p>
<dl> 
<dt><i>salt</i></dt> 
<dd>The salt as defined by RFC4106.</dd> 
<dt><i>icv_len</i></dt> 
<dd>The length of the Integrity Check Value in bytes as defined by RFC4106.</dd> 
<dt><i>aes_key</i>, <i>key_len</i></dt> 
<dd>The cipher key data. It must be either 16, 24 or 32 bytes as defined by RFC4106.</dd>
</dl> <h3>Bitmap Replay Protection (<i>IBV_FLOW_ACTION_ESP_REPLAY_BMP</i>)</h3>
<p>A shifting bitmap is used to identify which packets have already been transmitted. Each bit in the bitmap represents a packet, it is set if a packet with this ESP sequence number has been received and it passed authentication. If a packet with the same sequence is received, then the bit is already set, causing replay protection to drop the packet. The bitmap represents a window of <i>size</i> sequence numbers. If a newer sequence number is received, then the bitmap will shift to represent this as in RFC6479. The replay window cannot shift more than 2^31 sequence numbers forward.</p>
<p>This struct is to be provided in <i>replay_ptr</i> when <i>reply_proto</i> is set to <i>IBV_FLOW_ACTION_ESP_REPLAY_BMP</i>. In this mode reply_ptr and reply_len should point to a struct ibv_flow_action_esp_replay_bmp containing: <i>size</i> : The size of the bitmap.</p> <h3>ESP Encapsulation</h3>
<p>An <i>esp_encap</i> specification is required when <i>eps_attr</i> flags <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_TUNNEL</i> is set. It is used to provide the fields for the encapsulation header that is added/removed to/from packets. Tunnel and Transport mode are defined as in RFC4301. UDP encapsulation of ESP can be specified by providing the appropriate UDP header.</p>
<p>This setting is only used in <i>IB_UVERBS_FLOW_ACTION_ESP_FLAGS_FULL_OFFLOAD</i> mode.</p>
<dl> 
 
<dd> <pre><b>struct</b> ibv_flow_action_esp_encap {
    void        *val;        <i>/* pointer to struct ibv_flow_xxxx_filter */</i>
    <b>struct</b> ibv_flow_action_esp_encap   *next_ptr;
    uint16_t    len;            <i>/* Len of mask and pointer (separately) */</i>
    uint16_t    type;           <i>/* Use flow_spec enum */</i>
};
    </pre> </dd>
</dl>
<p>Each link in the list specifies a network header in the same manner as the flow steering API. The header should be selected from a supported header in `enum ibv_flow_spec_type'.</p> <h2>RETURN VALUE</h2>
<p>Upon success <i>ibv_create_flow_action_esp</i> will return a new <i>struct ibv_flow_action</i> object, on error NULL will be returned and errno will be set.</p>
<p>Upon success <i>ibv_modify_action_esp</i> will return 0. On error the value of errno will be returned. If ibv_modify_flow_action fails, it is guaranteed that the last action still holds. If it succeeds, there is a point in the future where the old action is applied on all packets until this point and the new one is applied on all packets from this point and on.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_create_flow/">ibv_create_flow</a>(3)</i>, <i>ibv_destroy_action(3)</i>, <i>RFC</i> <i>4106</i></p>
