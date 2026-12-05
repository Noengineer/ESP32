#pragma once
#include <TFT_eSPI.h>
// Neutral status display replaces personal photo backgrounds.
inline void drawStatus(TFT_eSPI& screen,const char* label,uint16_t color) {
  screen.fillScreen(color);
  screen.setTextColor(TFT_WHITE,color);
  screen.setTextDatum(MC_DATUM);
  screen.drawString(label,screen.width()/2,screen.height()/2,2);
}
