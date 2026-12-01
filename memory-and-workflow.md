# चार स्टेज, एक प्रोजेक्ट मेमोरी

## किस स्टेज में क्या तय होगा?

| स्टेज | काम और निकलने की शर्त |
|---|---|
| १ · स्टोरी बाइबल | नाम, लॉगलाइन, किरदार, रिश्ते, दुनिया के नियम और कीमत, लुक, आर्ट पसंद, सुराग और पूरे वॉल्यूम का चैप्टर प्लान दो। लेखक को सब एडिट करने दो। इसी वर्ज़न की मंज़ूरी पर approved_version सेट करो और स्टेज २ खोलो। |
| २ · साथ लिखना | मंज़ूर रोडमैप से प्रोलॉग, चैप्टर और एपिलॉग लिखो। हर बीट पर अंदर ही ड्राफ्ट और ह्यूमनाइज़र पास चलाओ। गिनती और Continue? दो। मंज़ूर बीट ही फाइनल टेक्स्ट में गिने जाएँ। पूरे चैप्टर का कार्ड रखो। एपिलॉग समेत सभी हिस्से मंज़ूर हों तब आर्ट हैंडऑफ़। |
| ३ · स्टोरीबोर्ड और इलस्ट्रेशन | मंज़ूर बीट के आईडी, लुक और आर्ट टोकन से कवर व चैप्टर चित्रों का हैंडऑफ़ बनता है। लेखक आर्ट मंज़ूर करे या टेक्स्ट-ओनली एडिशन चुने तब स्टेज ४। शॉट चुनने और लुक लॉक करने के लिए [विज़ुअल गाइड](illustration-and-storyboard.md) खोलो। |
| ४ · प्रूफ और ई-बुक | हर मंज़ूर बीट की असली कॉपी जुटाओ। टाइमलाइन, सुराग, आवाज़, स्पेलिंग, पेज, चैप्टर क्रम और आर्ट क्रेडिट मिलाओ। लेखक के फ़ॉन्ट व साइज़ या डिफ़ॉल्ट ए५ से लेआउट बनाओ। उपलब्ध एक्सपोर्ट से फाइल बनाकर खोलो और TOC जाँचो। |

लेखक हर स्टेज पर पीछे जा सकता है। बाइबल बदले तो version बढ़ाओ, approved_version खाली करो, असर वाले बीट, कार्ड और आर्ट पहचानो और स्टेज १ पर लौटो। दोबारा मंज़ूरी के बाद सिर्फ़ प्रभावित हिस्से फिर जाँचो। पहले की मंज़ूर कॉपियाँ तब तक बचाओ जब तक उनकी जगह नया वर्ज़न न आए।

## लोकल फाइल की डील

हर स्टोरी प्रोजेक्ट की अपनी `.co-writer/memory.json` है। इसे प्राइवेट रखो। इसमें बाइबल और काम की स्थिति है। पूरा गद्य अलग सेव होता है। text_ref प्रोजेक्ट के अंदर की सापेक्ष फाइल या चैट में लेखक के पास मौजूद बीट की स्थिर आईडी है। किसी दूसरे प्रोजेक्ट से आई मेमोरी अपने आप मत मिलाओ।

1. शुरू करते समय फाइल पढ़ो और नीचे का स्कीमा जाँचो। नई कहानी में revision शून्य, stage एक, pending और approved_version खाली, बाकी सूचियाँ ज़रूरत के हिसाब से रखो। पुरानी फाइल खराब हो या उसका वर्ज़न अनजान हो तो उसे बचाए रखो और सही कॉपी माँगो। पुराने चैप्टर कार्ड से सिर्फ़ लिखे हुए तथ्य भरो।
2. हर किरदार, तथ्य और बीज की आईडी स्थिर रखो। speaker और listener अलग किरदारों की मौजूदा आईडी हों। जोड़ी और context मिलकर आवाज़ लॉक करते हैं। उलटी दिशा अलग दर्ज करो। बदले रिश्ते पर example और since में नई वजह रखो। किसी किरदार का शक पक्का तथ्य बनाकर सेव मत करो।
3. नया बीट पहले अलग वर्ज़न में सेव करो। pending में उसका रेफ़रेंस रखो। “Continue” पिछला दिखाया बीट मंज़ूर करता है। उसी आईडी और वर्ज़न को beats में एक बार रखो, pending खाली करो, नया cursor सेट करो। पॉलिश मिलने पर सिर्फ़ pending वर्ज़न बदलो। पुराने मंज़ूर बीट में एडिट हो तो उसकी जगह नया मंज़ूर वर्ज़न आए; कुल शब्द मौजूदा beats से जोड़ो। दोबारा वही मंज़ूरी आए तो दूसरी कॉपी या गिनती मत जोड़ो।
4. बीज पहले planned है। मंज़ूर टेक्स्ट में पहली झलक आए तभी planted, plant में असली बीट और witnesses में जानने वालों की आईडी डालो। दोबारा दिखे तो echoed। खुलने पर paid और payoff में असली बीट भरो। रद्द हो तो retired रखो। payoff_target लेखक की निजी अगली मंज़िल है। अभी खुले राज़ को पाठक के सामने समय से पहले मत लाओ।
5. आख़िरी बीट दिखाते समय चैप्टर कार्ड को लंबित बताओ। मंज़ूरी पर उसी चैप्टर के कार्ड में वक्त, जगह, रिश्ते, नियम, बीज और अगला बीट पक्का करो। checkpoints में प्रति वॉल्यूम/चैप्टर सबसे नया कार्ड रखो। मंच के हिसाब से सेव पक्का होने के बाद ही सफलता बताओ।
6. एक लेखक/सेशन एक समय पर सेव करे। समानांतर इस्तेमाल में साझा लॉक लेकर revision दोबारा पढ़ो; पुरानी revision हो तो नए तथ्य पढ़कर बदलाव फिर मिलाओ। नई गद्य कॉपी पहले लिखो। नया JSON उसी फोल्डर की अस्थायी फाइल में लिखकर जाँचो, revision एक बढ़ाओ और एक ही rename/replace से बदलो। बीच में रुकने पर पुरानी वैध मेमोरी खुलनी चाहिए। अलग-अलग चैट के टकराते फैसलों में लेखक की मदद लो।
7. फाइल एक्सेस न मिले तो इसी स्कीमा का पूरा कॉपी करने योग्य JSON शुरू में या हैंडऑफ़ पर दो। बीच के टर्न में revision और छोटा बदलाव दो; चैप्टर के अंत का मेमोरी कार्ड साथ रहे। नई चैट में सबसे नया JSON और संबंधित मंज़ूर टेक्स्ट वापस लो। चैट में दिया कार्ड अपने आप डिस्क पर सेव नहीं होता।

## स्कीमा · वर्ज़न १

section के लिए पूरे वॉल्यूम में स्थिर नाम रखो, जैसे prologue, ch-01 और epilogue। cursor अगला मंज़ूर होने वाला बीट है। pending उसी पर है या पुराने बीट की पॉलिश है। beats में हर जगह की एक ही मंज़ूर एंट्री रखो। stage दो या आगे में approved_version और version बराबर हों। stage चार में art_status approved या text_only हो। ये आपसी रिश्ते स्कीमा की बनावट जाँचने के बाद अलग से जाँचो।

```json
{
  "type": "object",
  "properties": {
    "schema_version": {
      "const": 1
    },
    "project_id": {
      "type": "string",
      "minLength": 1
    },
    "revision": {
      "type": "integer",
      "minimum": 0
    },
    "stage": {
      "enum": [
        1,
        2,
        3,
        4
      ]
    },
    "bible": {
      "type": "object",
      "properties": {
        "version": {
          "type": "integer",
          "minimum": 1
        },
        "approved_version": {
          "anyOf": [
            {
              "type": "integer",
              "minimum": 1
            },
            {
              "type": "null"
            }
          ]
        },
        "title": {
          "type": "string",
          "minLength": 1
        },
        "logline": {
          "type": "string",
          "minLength": 1
        },
        "facts": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string",
                "minLength": 1
              },
              "text": {
                "type": "string",
                "minLength": 1
              },
              "origin": {
                "type": "string",
                "minLength": 1
              }
            },
            "required": [
              "id",
              "text",
              "origin"
            ],
            "additionalProperties": false
          }
        },
        "characters": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string",
                "minLength": 1
              },
              "name": {
                "type": "string",
                "minLength": 1
              },
              "want": {
                "type": "string",
                "minLength": 1
              },
              "mask": {
                "type": "string",
                "minLength": 1
              },
              "appearance": {
                "type": "array",
                "items": {
                  "type": "string",
                  "minLength": 1
                }
              },
              "speech": {
                "type": "string",
                "minLength": 1
              }
            },
            "required": [
              "id",
              "name",
              "want",
              "mask",
              "appearance",
              "speech"
            ],
            "additionalProperties": false
          }
        },
        "systems": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {
                "type": "string",
                "minLength": 1
              },
              "text": {
                "type": "string",
                "minLength": 1
              },
              "origin": {
                "type": "string",
                "minLength": 1
              }
            },
            "required": [
              "id",
              "text",
              "origin"
            ],
            "additionalProperties": false
          }
        },
        "outline": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "volume": {
                "type": "integer",
                "minimum": 1
              },
              "section": {
                "type": "string",
                "minLength": 1
              },
              "goal": {
                "type": "string",
                "minLength": 1
              },
              "words": {
                "type": "integer",
                "minimum": 1
              }
            },
            "required": [
              "volume",
              "section",
              "goal",
              "words"
            ],
            "additionalProperties": false
          }
        },
        "art_style": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        }
      },
      "required": [
        "version",
        "approved_version",
        "title",
        "logline",
        "facts",
        "characters",
        "systems",
        "outline",
        "art_style"
      ],
      "additionalProperties": false
    },
    "voice_locks": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "speaker": {
            "type": "string",
            "minLength": 1
          },
          "listener": {
            "type": "string",
            "minLength": 1
          },
          "context": {
            "type": "string",
            "minLength": 1
          },
          "address": {
            "enum": [
              "आप",
              "तुम",
              "तू",
              "formal",
              "familiar",
              "intimate"
            ]
          },
          "example": {
            "type": "string",
            "minLength": 1
          },
          "since": {
            "type": "string",
            "minLength": 1
          }
        },
        "required": [
          "speaker",
          "listener",
          "context",
          "address",
          "example",
          "since"
        ],
        "additionalProperties": false
      }
    },
    "seeds": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "detail": {
            "type": "string",
            "minLength": 1
          },
          "status": {
            "enum": [
              "planned",
              "planted",
              "echoed",
              "paid",
              "retired"
            ]
          },
          "plant": {
            "anyOf": [
              {
                "type": "object",
                "properties": {
                  "volume": {
                    "type": "integer",
                    "minimum": 1
                  },
                  "section": {
                    "type": "string",
                    "minLength": 1
                  },
                  "beat": {
                    "type": "integer",
                    "minimum": 1
                  }
                },
                "required": [
                  "volume",
                  "section",
                  "beat"
                ],
                "additionalProperties": false
              },
              {
                "type": "null"
              }
            ]
          },
          "payoff_target": {
            "type": "string",
            "minLength": 1
          },
          "payoff": {
            "anyOf": [
              {
                "type": "object",
                "properties": {
                  "volume": {
                    "type": "integer",
                    "minimum": 1
                  },
                  "section": {
                    "type": "string",
                    "minLength": 1
                  },
                  "beat": {
                    "type": "integer",
                    "minimum": 1
                  }
                },
                "required": [
                  "volume",
                  "section",
                  "beat"
                ],
                "additionalProperties": false
              },
              {
                "type": "null"
              }
            ]
          },
          "witnesses": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          }
        },
        "required": [
          "id",
          "detail",
          "status",
          "plant",
          "payoff_target",
          "payoff",
          "witnesses"
        ],
        "additionalProperties": false
      }
    },
    "cursor": {
      "type": "object",
      "properties": {
        "volume": {
          "type": "integer",
          "minimum": 1
        },
        "section": {
          "type": "string",
          "minLength": 1
        },
        "beat": {
          "type": "integer",
          "minimum": 1
        }
      },
      "required": [
        "volume",
        "section",
        "beat"
      ],
      "additionalProperties": false
    },
    "beats": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "at": {
            "type": "object",
            "properties": {
              "volume": {
                "type": "integer",
                "minimum": 1
              },
              "section": {
                "type": "string",
                "minLength": 1
              },
              "beat": {
                "type": "integer",
                "minimum": 1
              }
            },
            "required": [
              "volume",
              "section",
              "beat"
            ],
            "additionalProperties": false
          },
          "version": {
            "type": "integer",
            "minimum": 1
          },
          "text_ref": {
            "type": "string",
            "minLength": 1
          },
          "words": {
            "type": "integer",
            "minimum": 0
          },
          "estimated": {
            "type": "boolean"
          }
        },
        "required": [
          "id",
          "at",
          "version",
          "text_ref",
          "words",
          "estimated"
        ],
        "additionalProperties": false
      }
    },
    "pending": {
      "anyOf": [
        {
          "type": "object",
          "properties": {
            "id": {
              "type": "string",
              "minLength": 1
            },
            "at": {
              "type": "object",
              "properties": {
                "volume": {
                  "type": "integer",
                  "minimum": 1
                },
                "section": {
                  "type": "string",
                  "minLength": 1
                },
                "beat": {
                  "type": "integer",
                  "minimum": 1
                }
              },
              "required": [
                "volume",
                "section",
                "beat"
              ],
              "additionalProperties": false
            },
            "version": {
              "type": "integer",
              "minimum": 1
            },
            "text_ref": {
              "type": "string",
              "minLength": 1
            }
          },
          "required": [
            "id",
            "at",
            "version",
            "text_ref"
          ],
          "additionalProperties": false
        },
        {
          "type": "null"
        }
      ]
    },
    "checkpoints": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "volume": {
            "type": "integer",
            "minimum": 1
          },
          "section": {
            "type": "string",
            "minLength": 1
          },
          "revision": {
            "type": "integer",
            "minimum": 1
          },
          "block": {
            "type": "string",
            "minLength": 1
          }
        },
        "required": [
          "volume",
          "section",
          "revision",
          "block"
        ],
        "additionalProperties": false
      }
    },
    "art_status": {
      "enum": [
        "pending",
        "approved",
        "text_only"
      ]
    },
    "language": {
      "enum": [
        "hi",
        "en"
      ]
    },
    "visuals": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "beat_id",
          "beat_version",
          "hook",
          "board",
          "style",
          "output"
        ],
        "properties": {
          "beat_id": {
            "type": "string",
            "minLength": 1
          },
          "hook": {
            "type": "string",
            "minLength": 1
          },
          "board": {
            "type": "string",
            "minLength": 1
          },
          "style": {
            "type": "string",
            "minLength": 1
          },
          "output": {
            "type": "string",
            "minLength": 1
          },
          "beat_version": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    }
  },
  "required": [
    "schema_version",
    "project_id",
    "revision",
    "stage",
    "bible",
    "voice_locks",
    "seeds",
    "cursor",
    "beats",
    "pending",
    "checkpoints",
    "art_status",
    "language",
    "visuals"
  ],
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

## छोटी भरी हुई मिसाल — अभी बाइबल बन रही है

```json
{
  "schema_version": 1,
  "project_id": "ghanti",
  "revision": 1,
  "stage": 1,
  "bible": {
    "version": 1,
    "approved_version": null,
    "title": "दूसरी घंटी",
    "logline": "टिकट बाबू को एक बंद रूट का आख़िरी टिकट लौटाना है।",
    "facts": [
      {
        "id": "f1",
        "text": "दूसरी घंटी पर खिड़की बंद होती है।",
        "origin": "लेखक का ब्रीफ़"
      }
    ],
    "characters": [
      {
        "id": "a",
        "name": "नील",
        "want": "टिकट लौटाना",
        "mask": "हँसकर बात टालता है",
        "appearance": [],
        "speech": "धीरे बोलता है"
      },
      {
        "id": "b",
        "name": "इरा",
        "want": "खिड़की खुलवाना",
        "mask": "नियम याद दिलाती है",
        "appearance": [],
        "speech": "सीधा सवाल"
      }
    ],
    "systems": [],
    "outline": [
      {
        "volume": 1,
        "section": "prologue",
        "goal": "टिकट वापस आए",
        "words": 1500
      }
    ],
    "art_style": []
  },
  "voice_locks": [
    {
      "speaker": "a",
      "listener": "b",
      "context": "काउंटर पर",
      "address": "आप",
      "example": "आप रुकेंगी?",
      "since": "ब्रीफ़"
    }
  ],
  "seeds": [
    {
      "id": "s1",
      "detail": "टिकट पर दो छेद",
      "status": "planned",
      "plant": null,
      "payoff_target": "वॉल्यूम २",
      "payoff": null,
      "witnesses": []
    }
  ],
  "cursor": {
    "volume": 1,
    "section": "prologue",
    "beat": 1
  },
  "beats": [],
  "pending": null,
  "checkpoints": [],
  "art_status": "pending",
  "language": "hi",
  "visuals": []
}
```

## लोकल CLI के साथ काम

प्रोजेक्ट फोल्डर में co-writer status चलाओ। स्टोरी-बाइबल की मंज़ूर बातें JSON में उतारो। appearance और art_style के मंज़ूर टोकन बदलते वक्त बाइबल का वर्ज़न बदलो। Python में load(root) से पढ़ो और update(root, expected_revision, mutate) से बदलाव दो। कॉलबैक को पूरा मौजूदा डिक्शनरी मिलता है। लॉक अटका मिले तो पहले उसका PID जाँचो; लेखक बंद हो चुका हो तभी writer.lock हटाओ। बीट के text_ref को chapters/ के अंदर UTF-8 फाइल का सापेक्ष पथ रखो। ट्रैक किए प्रोजेक्ट में चैट रेफ़रेंस को एक्सपोर्ट से पहले असली फाइल से जोड़ो। बिना बीट ट्रैकिंग के chapters/ में साफ़, क्रमांक वाले .md चैप्टर रख सकते हो। ऐसे प्रोजेक्ट में हर फाइल प्रकाशन के लिए चुनी मानी जाती है। copyright.md में अपने हिंदी/अंग्रेज़ी क्रेडिट भरकर export --format html या md चलाओ।

Read language before every route. Old v1 snapshots missing language or visuals default to hi and an empty list on load. English address locks use formal/familiar/intimate. The example field fixes the actual terms of address and diction. Visual records point to the exact accepted beat version. A later prose revision marks earlier boards stale by version.
